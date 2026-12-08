#!/usr/bin/env python3
"""Exporta um ou mais `.cdb` do EDOPro para JSONL.

Útil para inspecionar o BabelCDB ou qualquer banco de idioma sem precisar do
jogo. A saída tem o mesmo formato de `game/data/cards/official_cards.jsonl`.

Uso:
    python3 tools/export_cdb.py ~/.cache/edopro-pt/cards.cdb
    python3 tools/export_cdb.py a.cdb b.cdb --out /tmp/cartas.jsonl
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from card_sources import load_cdb, merge_official  # noqa: E402
from ygo_common import write_jsonl  # noqa: E402


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cdbs", nargs="+", type=Path)
    parser.add_argument("--out", type=Path, default=None)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    cards = merge_official(load_cdb(path) for path in args.cdbs)
    out = args.out or Path.cwd() / "official_cards.jsonl"
    write_jsonl(out, cards)
    print(f"{len(cards)} cartas exportadas para {out}")


if __name__ == "__main__":
    main()
