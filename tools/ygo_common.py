"""Utilidades compartilhadas pelos scripts de catálogo/mapeamento.

Não depende de bibliotecas externas além de `rapidfuzz` (opcional, usado
quando disponível).
"""

from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path
from typing import Iterable, Iterator

# ---------------------------------------------------------------------------
# Pastas de origem (imagens baixadas do Cartas Caseiras)
# ---------------------------------------------------------------------------

DEFAULT_CUSTOM_DIRS = [
    Path(__file__).resolve().parent.parent
    / "YU-GI-OH COMPLETO/cartascaseiras_yugioh_classicas_todas",
    Path(__file__).resolve().parent.parent
    / "YU-GI-OH COMPLETO/cartascaseiras_yugioh_modernas_todas",
]

# Cache local do dump da API do YGOPRODeck (pt + en).
DEFAULT_CACHE_DIR = Path.home() / ".cache" / "ygoprodeck"

CARD_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}

# ---------------------------------------------------------------------------
# Normalização de nomes
# ---------------------------------------------------------------------------

_SUFFIX_RE = re.compile(
    r"(\s*-\s*c[oó]pia|\s*\(\s*\d+\s*\)\s*-\s*c[oó]pia|\s*__\d+)$",
    re.IGNORECASE,
)


def normalize(name: str) -> str:
    """Minúsculas, sem acento, sem pontuação, espaços colapsados."""
    name = unicodedata.normalize("NFKD", name)
    name = "".join(ch for ch in name if not unicodedata.combining(ch))
    name = name.lower()
    name = re.sub(r"[^a-z0-9]+", " ", name)
    return re.sub(r"\s+", " ", name).strip()


def strip_copy_suffix(name: str) -> str:
    """Remove sufixos de cópia do MediaFire (` - Copia`, `__1`, ...)."""
    previous = None
    while previous != name:
        previous = name
        name = _SUFFIX_RE.sub("", name).strip()
    return name


# ---------------------------------------------------------------------------
# Reparo de mojibake (nomes do Cartas Caseiras)
# ---------------------------------------------------------------------------
#
# Os nomes vieram com caracteres de CP866/CP437/CP1253 no lugar dos acentos.
# A tabela abaixo foi derivada comparando os nomes corrompidos com os nomes
# oficiais em português (API do YGOPRODeck). Ver `game/data/cards/mojibake_map.json`.
#
# Cada chave aponta para uma lista de candidatos, do mais provável ao menos.
# A maioria tem só um candidato; os ambíguos geram variantes testadas contra
# o catálogo oficial.

MOJIBAKE_CANDIDATES: dict[str, list[str]] = {
    "\u255e": ["ã"],      # ╞  Explos╞o        -> Explosão
    "\u0417": ["ç"],      # З  CaЗa           -> Caça
    "\u0437": ["ç", "º"],  # з  Nз1            -> Nº1
    "\u03b1": ["Ó"],      # α  HERαI          -> HERÓI
    "\u0431": ["í", "Í"],  # б  Espбrito       -> Espírito
    "\u0430": ["á"],      # а  Mаquinas       -> Máquinas
    "\u0440": ["Ó", "ó"],  # р  HERрI          -> HERÓI
    "\u0432": ["ó", "o"],  # в  Diabвlico      -> Diabólico
    "\u0412": ["é"],      # В  CibernВtica    -> Cibernética
    "\u0413": ["â"],      # Г  VulcГnico      -> Vulcânico
    "\u0433": ["ú"],      # г  Tгmulo         -> Túmulo
    "\u0423": ["ô"],      # У  ArquidemУnio   -> Arquidemônio
    "\u0418": ["ê"],      # И  ConvergИncia   -> Convergência
    "\u0421": ["Ç"],      # С  (reserva)
    "\u03a3": ["õ"],      # Σ  ProvisΣes      -> Provisões
    "\u2561": ["Á", "á"],  # ╡  ╡cido          -> Ácido
    "\u2553": ["Í", "í"],  # ╓  ╓ris           -> Íris
    "\u2562": ["Â"],      # ╢  ╢mbar          -> Âmbar
    "\u0444": ["õ"],      # ф  Portфes        -> Portões
    "\u0398": ["Ú"],      # Θ  Θltimo         -> Último
    "\u0415": ["à"],      # Е  Е Divindade    -> à Divindade
    "\u0420": ["É"],      # Р  Рbano          -> Ébano
    "\u0449": ["Ú"],      # щ  щltimo         -> Último
    "\u2565": ["Ê"],      # ╥  ╥xtase         -> Êxtase
}

# Caracteres acentuados que já chegaram corretos.
VALID_ACCENTED = set("áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇº°")


def is_mojibake_char(ch: str) -> bool:
    return ord(ch) > 127 and ch not in VALID_ACCENTED


def has_mojibake(name: str) -> bool:
    return any(is_mojibake_char(ch) for ch in name)


def repair_variants(name: str, max_variants: int = 64) -> Iterator[str]:
    """Gera variantes reparadas do nome, da mais provável à menos.

    Se não houver nenhum caractere de mojibake, devolve o próprio nome.
    """
    slots: list[list[str]] = []
    for ch in name:
        if ch in MOJIBAKE_CANDIDATES:
            slots.append(MOJIBAKE_CANDIDATES[ch])
        else:
            slots.append([ch])

    # Produto cartesiano limitado.
    results: list[str] = [""]
    for options in slots:
        if len(results) * len(options) > max_variants:
            # Mantém apenas o primeiro candidato para os caracteres restantes.
            options = options[:1]
        results = [prefix + option for prefix in results for option in options]
        if len(results) > max_variants:
            results = results[:max_variants]

    # A primeira variante coincide com a ordem dos candidatos.
    yield from results


def repair(name: str) -> str:
    """Reparo determinístico (primeiro candidato de cada caractere)."""
    return next(repair_variants(name, max_variants=1))


# ---------------------------------------------------------------------------
# Carregamento de arquivos
# ---------------------------------------------------------------------------


def read_json(path: Path):
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def write_json(path: Path, data, *, indent: int | None = 2) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=indent)
        fh.write("\n")


def read_jsonl(path: Path) -> Iterable[dict]:
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                yield json.loads(line)


def write_jsonl(path: Path, rows: Iterable[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False))
            fh.write("\n")


def list_custom_cards(dirs: Iterable[Path] = DEFAULT_CUSTOM_DIRS) -> list[dict]:
    """Lista as imagens de cartas caseiras.

    Retorna entradas com `file`, `name` (nome original), `repaired`,
    `normalized`, `folder` e `size`.
    """
    cards: list[dict] = []
    for folder in dirs:
        folder = Path(folder)
        if not folder.is_dir():
            continue
        for path in sorted(folder.iterdir()):
            if not path.is_file() or path.suffix.lower() not in CARD_EXTENSIONS:
                continue
            original = path.stem
            cleaned = strip_copy_suffix(original)
            cards.append(
                {
                    "file": path.name,
                    "folder": folder.name,
                    "name": original,
                    "base_name": cleaned,
                    "repaired": repair(cleaned),
                    "normalized": normalize(repair(cleaned)),
                    "size": path.stat().st_size,
                }
            )
    return cards


def official_index(cards: Iterable[dict]) -> dict[str, list[dict]]:
    """Índice `nome normalizado -> cartas oficiais`."""
    index: dict[str, list[dict]] = {}
    for card in cards:
        index.setdefault(normalize(card["name_pt"]), []).append(card)
    return index
