#!/usr/bin/env python3
"""Gera o mapeamento reverso EDOPro -> cartas/imagens caseiras."""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "data/cards/official_cards.jsonl"
MAPPING = ROOT / "data/mapping/name_mapping.json"
PICS = ROOT / "expansions/pics"
OUT_CSV = ROOT / "data/mapping/edopro_correspondencia_cartas_caseiras.csv"
OUT_JSON = ROOT / "data/mapping/edopro_correspondencia_cartas_caseiras.json"


def read_jsonl(path: Path):
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                yield json.loads(line)


def main() -> None:
    official = {int(card["id"]): card for card in read_jsonl(CARDS)}
    mapping = json.loads(MAPPING.read_text(encoding="utf-8"))["cards"]

    by_passcode: dict[int, list[dict]] = defaultdict(list)
    for entry in mapping.values():
        if entry.get("status") == "matched" and entry.get("passcode") is not None:
            by_passcode[int(entry["passcode"])].append(entry)

    rows = []
    for passcode in sorted(by_passcode):
        card = official.get(passcode, {})
        entries = by_passcode[passcode]
        sources = sorted(
            {f"{entry['folder']}/{entry['file']}" for entry in entries}
        )
        pic = next(
            (path.name for path in sorted(PICS.glob(f"{passcode}.*")) if path.is_file()),
            "",
        )
        rows.append(
            {
                "passcode": passcode,
                "nome_edopro_pt": card.get("name", ""),
                "nome_edopro_en": card.get("name_en", ""),
                "imagem_edopro": f"expansions/pics/{pic}" if pic else "",
                "imagens_yu_gi_oh_completo": " | ".join(sources),
                "quantidade_imagens": len(sources),
            }
        )

    fields = list(rows[0]) if rows else [
        "passcode", "nome_edopro_pt", "nome_edopro_en", "imagem_edopro",
        "imagens_yu_gi_oh_completo", "quantidade_imagens",
    ]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    report = {
        "generated_by": "tools/build_edopro_correspondence.py",
        "description": "Cartas do catálogo EDOPro que possuem imagem no acervo caseiro.",
        "count": len(rows),
        "rows": rows,
    }
    OUT_JSON.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Cartas mapeadas: {len(rows)}")
    print(f"CSV: {OUT_CSV}")
    print(f"JSON: {OUT_JSON}")


if __name__ == "__main__":
    main()
