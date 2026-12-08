#!/usr/bin/env python3
"""Gera o catálogo de cartas oficial + lista de cartas caseiras.

Fontes oficiais (em ordem de prioridade):
  1. `cards.cdb` do EDOPro em português      (nomes oficiais PT)
  2. `cards-unofficial.cdb` do EDOPro        (cartas de anime/jogo)
  3. Dump `pt.json` do YGOPRODeck            (complemento + `name_en`)
  4. Dump `en.json` do YGOPRODeck            (complemento em inglês)

O CDB em português vem do projeto comunitário Team13fr/IgnisMulti, que é o
mesmo formato lido pelo EDOPro. Assim os nomes ficam alinhados com o jogo.

Saída:
  - `game/data/cards/official_cards.jsonl` (uma carta por linha)
  - `game/data/cards/custom_cards.json`
  - `game/data/cards/mojibake_map.json`

Uso:
    python3 tools/build_catalog.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from card_sources import load_cdb, load_ygoprodeck, merge_official  # noqa: E402
from ygo_common import (  # noqa: E402
    DEFAULT_CACHE_DIR,
    DEFAULT_CUSTOM_DIRS,
    MOJIBAKE_CANDIDATES,
    list_custom_cards,
    write_json,
    write_jsonl,
)

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CDB_DIR = Path.home() / ".cache" / "edopro-pt"
DEFAULT_OUT = ROOT / "game" / "data" / "cards"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cdb",
        type=Path,
        action="append",
        dest="cdbs",
        help="Arquivo .cdb do EDOPro (pode repetir). Padrão: cards.cdb e cards-unofficial.cdb",
    )
    parser.add_argument(
        "--en-cache",
        type=Path,
        default=DEFAULT_CACHE_DIR / "en.json",
        help="Dump em inglês do YGOPRODeck (opcional)",
    )
    parser.add_argument(
        "--pt-cache",
        type=Path,
        default=DEFAULT_CACHE_DIR / "pt.json",
        help="Dump em português do YGOPRODeck (opcional)",
    )
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument(
        "--custom-dir",
        type=Path,
        action="append",
        dest="custom_dirs",
        help="Pasta de imagens caseiras (pode repetir; padrão: as duas do projeto)",
    )
    return parser.parse_args()


def resolve_cdbs(args: argparse.Namespace) -> list[Path]:
    if args.cdbs:
        return list(args.cdbs)
    defaults = [DEFAULT_CDB_DIR / "cards.cdb", DEFAULT_CDB_DIR / "cards-unofficial.cdb"]
    return [path for path in defaults if path.is_file()]


def main() -> None:
    args = parse_args()
    out: Path = args.out
    out.mkdir(parents=True, exist_ok=True)

    cdbs = resolve_cdbs(args)
    if not cdbs:
        raise SystemExit(
            "Nenhum .cdb encontrado.\n"
            "Baixe os arquivos em português com:\n"
            "  mkdir -p ~/.cache/edopro-pt\n"
            "  cd ~/.cache/edopro-pt\n"
            "  for f in cards.cdb cards-unofficial.cdb; do\n"
            "    curl -L -O \"https://raw.githubusercontent.com/Team13fr/IgnisMulti/"
            "master/Portugu%C3%AAs/$f\"\n"
            "  done"
        )

    sources = [load_cdb(path) for path in cdbs]
    sources.append(load_ygoprodeck(args.pt_cache))
    sources.append(load_ygoprodeck(args.en_cache))
    official = merge_official(sources)
    write_jsonl(out / "official_cards.jsonl", official)

    custom_dirs = args.custom_dirs or DEFAULT_CUSTOM_DIRS
    custom = list_custom_cards(custom_dirs)
    write_json(out / "custom_cards.json", custom, indent=None)

    mojibake = {
        "description": "Mapa de reparo dos nomes corrompidos do Cartas Caseiras",
        "source": "Derivado por alinhamento com os nomes oficiais em PT",
        "candidates": {
            f"U+{ord(ch):04X}": {"char": ch, "candidates": options}
            for ch, options in MOJIBAKE_CANDIDATES.items()
        },
    }
    write_json(out / "mojibake_map.json", mojibake)

    total_bytes = sum(c["size"] for c in custom)
    repaired = sum(1 for c in custom if c["repaired"] != c["base_name"])
    print(f"Cartas oficiais:      {len(official)}")
    print(f"  fontes:             {', '.join(path.name for path in cdbs)}")
    print(f"Cartas caseiras:      {len(custom)}  ({total_bytes / 1024 / 1024:.1f} MiB)")
    print(f"Nomes reparados:      {repaired}")
    print(f"Saída:                {out}")
    print(f"  - official_cards.jsonl ({(out / 'official_cards.jsonl').stat().st_size / 1024 / 1024:.1f} MiB)")
    print("  - custom_cards.json")
    print("  - mojibake_map.json")


if __name__ == "__main__":
    main()
