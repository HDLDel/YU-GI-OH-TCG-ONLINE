#!/usr/bin/env python3
"""Mapeia as cartas caseiras para passcodes oficiais.

Pipeline:
  1. Lê `game/data/cards/official_cards.jsonl`.
  2. Repara o mojibake dos nomes das imagens caseiras.
  3. Casa por nome normalizado exato (incluindo aliases PT/EN).
  4. Casa por ordem de palavras / nome sem espaços.
  5. Casa sufixos de cópia colados (`Mago Negro1` -> `Mago Negro`).
  6. Por último, similaridade conservadora (rapidfuzz).

Regras de aceitação do fuzzy:
  - score >= 98 E os conjuntos de palavras não são subconjunto estrito;
  - caso contrário, fica para revisão manual.

Isso evita erros do tipo `Neos Aqua` -> `Neos` ou
`Murro da Destruição` -> `Murro da Destruição Contínuo`.

Uso:
    python3 tools/build_mapping.py
    python3 tools/build_mapping.py --limit 100
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ygo_common import (  # noqa: E402
    DEFAULT_CUSTOM_DIRS,
    list_custom_cards,
    normalize,
    read_jsonl,
    repair_variants,
    write_json,
)

try:
    from rapidfuzz import fuzz, process
except ImportError:  # pragma: no cover
    fuzz = None
    process = None

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CARDS = ROOT / "game" / "data" / "cards"
DEFAULT_OUT = ROOT / "game" / "data" / "mapping"

MATCH_THRESHOLD = 98.0
REVIEW_THRESHOLD = 90.0
FUZZY_CANDIDATES = 4

SOURCE_PRIORITY = {
    "cards.cdb": 0,
    "cards-unofficial.cdb": 1,
}

ATTACHED_NUMBER_RE = re.compile(r"(?<=[^\d\s])(\d+)$")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cards-dir", type=Path, default=DEFAULT_CARDS)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument(
        "--custom-dir",
        type=Path,
        action="append",
        dest="custom_dirs",
        help="Pasta de imagens caseiras (pode repetir)",
    )
    parser.add_argument("--limit", type=int, default=0, help="Processa só N cartas")
    parser.add_argument(
        "--aliases",
        type=Path,
        default=DEFAULT_OUT / "aliases_pt_en.json",
        help="Aliases PT -> oficial verificados manualmente",
    )
    parser.add_argument(
        "--special",
        type=Path,
        default=DEFAULT_OUT / "special_cards.json",
        help="Cartas anime-only e itens a excluir",
    )
    parser.add_argument("--match-threshold", type=float, default=MATCH_THRESHOLD)
    parser.add_argument("--review-threshold", type=float, default=REVIEW_THRESHOLD)
    return parser.parse_args()


def card_priority(card: dict) -> int:
    return SOURCE_PRIORITY.get(card.get("source", ""), 2)


def card_names(card: dict) -> list[str]:
    names = [card.get("name") or ""]
    for alias in card.get("aliases", []):
        names.append(alias.get("name") or "")
    return [name for name in names if name]


def load_official(cards_dir: Path):
    official = list(read_jsonl(cards_dir / "official_cards.jsonl"))

    name_index: dict[str, list[tuple[dict, str]]] = defaultdict(list)
    token_index: dict[tuple[str, ...], list[tuple[dict, str]]] = defaultdict(list)
    joined_index: dict[str, list[tuple[dict, str]]] = defaultdict(list)
    seen: set[tuple[int, str]] = set()

    usable = []
    for card in official:
        if not card.get("type"):  # placeholders/internos do CDB
            continue
        usable.append(card)
        for name in card_names(card):
            normalized = normalize(name)
            if not normalized:
                continue
            key = (card["id"], normalized)
            if key in seen:
                continue
            seen.add(key)
            entry = (card, name)
            name_index[normalized].append(entry)
            token_index[tuple(sorted(normalized.split()))].append(entry)
            joined_index[normalized.replace(" ", "")].append(entry)

    for index in (name_index, token_index, joined_index):
        for entries in index.values():
            entries.sort(key=lambda item: (card_priority(item[0]), item[0]["id"]))

    return usable, name_index, token_index, joined_index


def csv_row(entry: dict) -> dict:
    return {
        "arquivo": entry["file"],
        "pasta": entry["folder"],
        "nome_original": entry["name"],
        "nome_reparado": entry["repaired"],
        "passcode": entry["passcode"] if entry["passcode"] is not None else "",
        "nome_oficial": entry["official_name"] or "",
        "nome_oficial_en": entry["official_name_en"] or "",
        "nome_casado": entry["matched_name"] or "",
        "confianca": entry["confidence"],
        "metodo": entry["method"] or "",
    }


CSV_FIELDS = [
    "arquivo",
    "pasta",
    "nome_original",
    "nome_reparado",
    "passcode",
    "nome_oficial",
    "nome_oficial_en",
    "nome_casado",
    "confianca",
    "metodo",
]


def write_csv(path: Path, entries: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_FIELDS, lineterminator="\n")
        writer.writeheader()
        for entry in entries:
            writer.writerow(csv_row(entry))


def make_entry(
    card: dict,
    card_entry: dict,
    *,
    passcode,
    official_name,
    official_name_en,
    matched_name,
    confidence,
    method,
    status,
    matched_passcodes=None,
) -> dict:
    return {
        "file": card["file"],
        "folder": card["folder"],
        "name": card["name"],
        "base_name": card["base_name"],
        "repaired": card_entry["repaired"],
        "passcode": passcode,
        "official_name": official_name,
        "official_name_en": official_name_en,
        "matched_name": matched_name,
        "confidence": confidence,
        "method": method,
        "status": status,
        "alternatives": matched_passcodes or [],
    }


def entry_from_match(card: dict, repaired: str, match: tuple[dict, str], method: str) -> dict:
    official_card, matched_name = match
    alternatives = []
    return {
        "file": card["file"],
        "folder": card["folder"],
        "name": card["name"],
        "base_name": card["base_name"],
        "repaired": repaired,
        "passcode": official_card["id"],
        "official_name": official_card.get("name", ""),
        "official_name_en": official_card.get("name_en", ""),
        "matched_name": matched_name,
        "confidence": 1.0 if method.startswith("exact") else 0.99,
        "method": method,
        "status": "matched",
        "alternatives": alternatives,
    }


def special_entry(card: dict, repaired: str, status: str, info: dict) -> dict:
    return {
        "file": card["file"],
        "folder": card["folder"],
        "name": card["name"],
        "base_name": card["base_name"],
        "repaired": repaired,
        "passcode": None,
        "official_name": info.get("name_en") or info.get("name") or "",
        "official_name_en": info.get("name_en") or "",
        "matched_name": info.get("name") or "",
        "confidence": 0.0,
        "method": status,
        "status": status,
        "alternatives": [],
        "note": info.get("note", ""),
    }


def match_card(
    card: dict,
    name_index,
    token_index,
    joined_index,
    keys,
    by_id: dict[int, dict],
    aliases: dict[str, dict],
    special: dict[str, dict],
    match_threshold: float,
    review_threshold: float,
) -> dict:
    variants = list(repair_variants(card["base_name"], max_variants=64))
    normalized_variants = [(variant, normalize(variant)) for variant in variants]

    # -1) Cartas anime-only e itens excluidos (verso, etc.).
    for variant, normalized in normalized_variants:
        info = special.get(normalized)
        if not info:
            continue
        return special_entry(card, variant, info["_status"], info)

    # 0) Alias verificado manualmente (PT -> nome oficial/passcode).
    for variant, normalized in normalized_variants:
        alias = aliases.get(normalized)
        if not alias:
            continue
        official_card = by_id.get(alias.get("passcode"))
        if not official_card:
            continue
        entry = entry_from_match(
            card, variant, (official_card, official_card.get("name", "")), "alias"
        )
        entry["confidence"] = 1.0
        entry["alias_source"] = alias.get("source", "manual")
        return entry

    # 1) Exato (nome principal ou alias).
    for variant, normalized in normalized_variants:
        if normalized in name_index:
            return entry_from_match(card, variant, name_index[normalized][0], "exact")

    # 2) Sufixo de cópia colado: "Mago Negro1" -> "Mago Negro".
    attached = ATTACHED_NUMBER_RE.search(card["base_name"])
    if attached:
        stripped = card["base_name"][: attached.start()].rstrip()
        for variant in repair_variants(stripped, max_variants=16):
            normalized = normalize(variant)
            info = special.get(normalized)
            if info:
                return special_entry(card, variant, info["_status"], info)
            alias = aliases.get(normalized)
            if alias:
                official_card = by_id.get(alias.get("passcode"))
                if official_card:
                    entry = entry_from_match(
                        card, variant, (official_card, official_card.get("name", "")), "alias-numbered"
                    )
                    entry["confidence"] = 1.0
                    entry["alias_source"] = alias.get("source", "manual")
                    return entry
            if normalized in name_index:
                entry = entry_from_match(card, variant, name_index[normalized][0], "exact-numbered")
                return entry

    # 3) Mesmas palavras em outra ordem ("Laser Cyclon" / "Cyclon Laser").
    for variant, normalized in normalized_variants:
        toks = tuple(sorted(normalized.split()))
        if toks in token_index:
            return entry_from_match(card, variant, token_index[toks][0], "token-order")

    # 4) Nome sem espaços ("Macro Cosmo" / "Macrocosmo").
    for variant, normalized in normalized_variants:
        joined = normalized.replace(" ", "")
        if joined in joined_index:
            return entry_from_match(card, variant, joined_index[joined][0], "joined")

    # 5) Similaridade, com trava contra subconjunto estrito de palavras.
    if process is None or fuzz is None:
        return make_entry(
            card, {"repaired": card["repaired"]},
            passcode=None, official_name=None, official_name_en=None,
            matched_name=None, confidence=0.0, method=None, status="unmatched",
        )

    best = None  # (score, variant, key)
    for variant, normalized in normalized_variants[:FUZZY_CANDIDATES]:
        if not normalized:
            continue
        result = process.extractOne(
            normalized, keys, scorer=fuzz.WRatio, score_cutoff=review_threshold
        )
        if not result:
            continue
        key, score, _ = result
        if best is None or score > best[0]:
            best = (score, variant, key)

    if best is None:
        return make_entry(
            card, {"repaired": card["repaired"]},
            passcode=None, official_name=None, official_name_en=None,
            matched_name=None, confidence=0.0, method=None, status="unmatched",
        )

    score, variant, key = best
    official_card, matched_name = name_index[key][0]
    custom_tokens = set(normalize(variant).split())
    official_tokens = set(normalize(matched_name).split())
    strict_subset = (custom_tokens < official_tokens) or (official_tokens < custom_tokens)

    status = "matched" if (score >= match_threshold and not strict_subset) else "review"
    return make_entry(
        card, {"repaired": variant},
        passcode=official_card["id"],
        official_name=official_card.get("name", ""),
        official_name_en=official_card.get("name_en", ""),
        matched_name=matched_name,
        confidence=round(score / 100.0, 4),
        method="fuzzy",
        status=status,
    )


def build_report(entries: list[dict], official_count: int, thresholds: tuple[float, float]) -> str:
    counts = Counter(entry["status"] for entry in entries)
    methods = Counter(entry["method"] for entry in entries if entry["status"] == "matched")
    total = len(entries)
    matched = counts["matched"]
    review = counts["review"]
    unmatched = counts["unmatched"]
    custom = counts["custom"]
    excluded = counts["excluded"]

    fake_by_passcode: dict[int, list[str]] = defaultdict(list)
    for entry in entries:
        if entry["status"] == "matched" and entry["passcode"] is not None:
            fake_by_passcode[entry["passcode"]].append(entry["file"])
    collisions = {k: v for k, v in fake_by_passcode.items() if len(v) > 1}

    lines: list[str] = []
    lines.append("# Relatório de mapeamento das cartas caseiras")
    lines.append("")
    lines.append("Gerado por `tools/build_mapping.py`.")
    lines.append("")
    lines.append("## Resumo")
    lines.append("")
    lines.append(f"- Cartas oficiais no catálogo: **{official_count:,}**".replace(",", "."))
    lines.append(f"- Cartas caseiras analisadas: **{total:,}**".replace(",", "."))
    lines.append(
        f"- Casadas automaticamente: **{matched:,}** ({matched / total:.1%})".replace(",", ".")
    )
    lines.append(f"- Para revisão manual: **{review:,}** ({review / total:.1%})".replace(",", "."))
    lines.append(f"- Sem correspondência: **{unmatched:,}** ({unmatched / total:.1%})".replace(",", "."))
    lines.append(f"- Anime-only (custom): **{custom:,}** ({custom / total:.1%})".replace(",", "."))
    lines.append(f"- Excluídas (não jogáveis): **{excluded:,}**".replace(",", "."))
    lines.append("")
    lines.append("### Como as cartas casaram")
    lines.append("")
    for method, count in methods.most_common():
        lines.append(f"- `{method}`: **{count:,}**".replace(",", "."))
    lines.append("")
    lines.append(
        f"Fuzzy só é aceito com score ≥ {thresholds[0]:.0f} e sem subconjunto "
        f"estrito de palavras. Entre {thresholds[1]:.0f} e {thresholds[0]:.0f} "
        "vai para revisão."
    )
    lines.append("")
    lines.append("## Colisões de passcode")
    lines.append("")
    lines.append(
        "Várias imagens apontando para a mesma carta oficial. Pode ser arte "
        "alternativa, cópia do mesmo arquivo ou erro de mapeamento. Revisar "
        "antes de gerar o `.cdb`."
    )
    lines.append("")
    lines.append(f"- Passcodes com mais de um arquivo: **{len(collisions):,}**".replace(",", "."))
    lines.append("")
    if collisions:
        lines.append("| Passcode | Qtd | Arquivos |")
        lines.append("|---:|---:|---|")
        for passcode, files in sorted(collisions.items(), key=lambda kv: -len(kv[1]))[:30]:
            names = " · ".join(f"`{name}`" for name in files[:6])
            if len(files) > 6:
                names += f" · (+{len(files) - 6})"
            lines.append(f"| {passcode} | {len(files)} | {names} |")
        lines.append("")

    lines.append("## Amostra para revisão manual")
    lines.append("")
    review_entries = [e for e in entries if e["status"] == "review"]
    for entry in sorted(review_entries, key=lambda e: e["confidence"])[:60]:
        lines.append(
            f"- **{entry['name']}** → `{entry['official_name']}` "
            f"({entry['confidence']:.2f}) — `{entry['file']}`"
        )
    if not review_entries:
        lines.append("- Nenhuma.")
    lines.append("")

    lines.append("## Amostra sem correspondência")
    lines.append("")
    unmatched_entries = [e for e in entries if e["status"] == "unmatched"]
    for entry in unmatched_entries[:60]:
        lines.append(f"- **{entry['name']}** (reparado: `{entry['repaired']}`)")
    if not unmatched_entries:
        lines.append("- Nenhuma.")
    lines.append("")

    lines.append("## Cartas anime-only (custom)")
    lines.append("")
    lines.append(
        "Sem equivalente OCG/TCG no catálogo. Precisam de entrada própria no "
        "`.cdb` caseiro (e, se tiverem efeito, de script Lua manual)."
    )
    lines.append("")
    custom_entries = [e for e in entries if e["status"] == "custom"]
    for entry in custom_entries:
        lines.append(f"- **{entry['name']}** (`{entry['official_name']}`) — `{entry['file']}`")
    if not custom_entries:
        lines.append("- Nenhuma.")
    lines.append("")

    lines.append("## Itens excluídos")
    lines.append("")
    excluded_entries = [e for e in entries if e["status"] == "excluded"]
    for entry in excluded_entries:
        lines.append(f"- **{entry['name']}** — {entry.get('note', '')} (`{entry['file']}`)")
    if not excluded_entries:
        lines.append("- Nenhum.")
    lines.append("")

    return "\n".join(lines)


def main() -> None:
    args = parse_args()
    official, name_index, token_index, joined_index = load_official(args.cards_dir)
    keys = list(name_index.keys())
    by_id = {card["id"]: card for card in official}

    aliases = {}
    if args.aliases.is_file():
        with args.aliases.open("r", encoding="utf-8") as fh:
            aliases = json.load(fh).get("aliases", {})

    special: dict[str, dict] = {}
    if args.special.is_file():
        with args.special.open("r", encoding="utf-8") as fh:
            raw = json.load(fh)
        for status, group in (("custom", raw.get("anime_only", {})), ("excluded", raw.get("exclude", {}))):
            for key, info in group.items():
                special[key] = {**info, "_status": status}

    custom_dirs = args.custom_dirs or DEFAULT_CUSTOM_DIRS
    custom = list_custom_cards(custom_dirs)
    if args.limit:
        custom = custom[: args.limit]

    entries = [
        match_card(
            card,
            name_index,
            token_index,
            joined_index,
            keys,
            by_id,
            aliases,
            special,
            args.match_threshold,
            args.review_threshold,
        )
        for card in custom
    ]
    entries.sort(key=lambda e: (e["folder"], e["file"].lower()))

    out: Path = args.out
    out.mkdir(parents=True, exist_ok=True)

    mapping = {
        "generated_by": "tools/build_mapping.py",
        "official_source": "game/data/cards/official_cards.jsonl (CDB PT + YGOPRODeck)",
        "thresholds": {
            "match": args.match_threshold,
            "review": args.review_threshold,
        },
        "counts": dict(Counter(e["status"] for e in entries)),
        "cards": {
            f"{entry['folder']}/{entry['file']}": entry for entry in entries
        },
    }
    write_json(out / "name_mapping.json", mapping)

    write_csv(out / "matched.csv", [e for e in entries if e["status"] == "matched"])
    write_csv(out / "review.csv", [e for e in entries if e["status"] == "review"])
    write_csv(out / "unmatched.csv", [e for e in entries if e["status"] == "unmatched"])
    write_csv(out / "custom.csv", [e for e in entries if e["status"] == "custom"])
    write_csv(out / "excluded.csv", [e for e in entries if e["status"] == "excluded"])

    report = build_report(entries, len(official), (args.match_threshold, args.review_threshold))
    (out / "report.md").write_text(report, encoding="utf-8")

    counts = Counter(e["status"] for e in entries)
    print(f"Cartas oficiais: {len(official)}")
    print(f"Cartas caseiras: {len(entries)}")
    print(f"  casadas:   {counts['matched']}")
    print(f"  revisão:   {counts['review']}")
    print(f"  sem match: {counts['unmatched']}")
    print(f"  custom:    {counts['custom']}")
    print(f"  excluídas: {counts['excluded']}")
    print(f"Saída: {out}")


if __name__ == "__main__":
    main()
