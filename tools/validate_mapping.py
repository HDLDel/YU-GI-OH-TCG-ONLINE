#!/usr/bin/env python3
"""Valida o mapeamento das cartas caseiras antes de gerar as expansões.

Checagens:
  - todo `status` é conhecido;
  - cartas casadas têm `passcode` que existe no catálogo oficial;
  - o nome oficial gravado bate com o catálogo;
  - cartas custom/excluídas não têm passcode;
  - não há arquivos repetidos em `name_mapping.json`;
  - os aliases apontam para passcodes existentes;
  - as contagens do JSON batem com os status das cartas;
  - as imagens de origem existem (aviso, não erro).

Uso:
    python3 tools/validate_mapping.py
    python3 tools/validate_mapping.py --strict
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ygo_common import DEFAULT_CUSTOM_DIRS, read_jsonl  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MAPPING = ROOT / "game" / "data" / "mapping"
DEFAULT_CARDS = ROOT / "game" / "data" / "cards"

KNOWN_STATUSES = {"matched", "review", "unmatched", "custom", "excluded"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mapping", type=Path, default=DEFAULT_MAPPING)
    parser.add_argument("--cards", type=Path, default=DEFAULT_CARDS)
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Trata avisos (ex.: imagem ausente) como erro",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    errors: list[str] = []
    warnings: list[str] = []

    mapping_path = args.mapping / "name_mapping.json"
    aliases_path = args.mapping / "aliases_pt_en.json"
    special_path = args.mapping / "special_cards.json"
    official_path = args.cards / "official_cards.jsonl"

    if not mapping_path.is_file():
        print(f"ERRO: {mapping_path} não existe. Rode tools/build_mapping.py.")
        return 2

    mapping = json.loads(mapping_path.read_text(encoding="utf-8"))
    cards = mapping.get("cards", {})
    official = {card["id"]: card for card in read_jsonl(official_path)}

    # 1) Status e passcodes.
    status_counts = Counter()
    for file, entry in cards.items():
        status = entry.get("status")
        status_counts[status] += 1
        if status not in KNOWN_STATUSES:
            errors.append(f"{file}: status desconhecido {status!r}")
            continue
        expected_key = f"{entry.get('folder')}/{entry.get('file')}"
        if expected_key != file:
            errors.append(f"{file}: chave deveria ser {expected_key!r}")

        passcode = entry.get("passcode")
        if status == "matched":
            if not isinstance(passcode, int):
                errors.append(f"{file}: casada sem passcode inteiro")
                continue
            official_card = official.get(passcode)
            if not official_card:
                errors.append(f"{file}: passcode {passcode} não existe no catálogo")
                continue
            if entry.get("official_name") != official_card.get("name"):
                errors.append(
                    f"{file}: nome oficial {entry.get('official_name')!r} != "
                    f"{official_card.get('name')!r}"
                )
        elif status in {"custom", "excluded"}:
            if passcode not in (None, ""):
                errors.append(f"{file}: status {status} não deveria ter passcode")

    # 2) Contagens declaradas.
    declared = mapping.get("counts", {})
    for status, count in status_counts.items():
        if declared.get(status, 0) != count:
            errors.append(
                f"counts[{status!r}] = {declared.get(status, 0)}, real = {count}"
            )
    for status in declared:
        if status not in status_counts:
            errors.append(f"counts[{status!r}] declarado mas nenhuma carta tem esse status")

    # 3) Aliases.
    alias_count = 0
    if aliases_path.is_file():
        aliases = json.loads(aliases_path.read_text(encoding="utf-8")).get("aliases", {})
        alias_count = len(aliases)
        for key, alias in aliases.items():
            pid = alias.get("passcode")
            official_card = official.get(pid)
            if not official_card:
                errors.append(f"alias {key!r}: passcode {pid} não existe")
                continue
            expected_en = official_card.get("name_en") or official_card.get("name")
            if alias.get("official_name_en") not in (None, expected_en):
                errors.append(
                    f"alias {key!r}: nome EN {alias.get('official_name_en')!r} "
                    f"!= {expected_en!r}"
                )
            if alias.get("target") not in (None, official_card.get("name")):
                warnings.append(
                    f"alias {key!r}: target {alias.get('target')!r} difere do "
                    f"nome PT atual {official_card.get('name')!r}"
                )

    # 4) Conflito entre alias e cartas especiais.
    if special_path.is_file() and aliases_path.is_file():
        special = json.loads(special_path.read_text(encoding="utf-8"))
        special_keys = set(special.get("anime_only", {})) | set(special.get("exclude", {}))
        aliases = json.loads(aliases_path.read_text(encoding="utf-8")).get("aliases", {})
        for key in sorted(special_keys & set(aliases)):
            errors.append(f"{key!r}: aparece como alias e como carta especial")

    # 5) Imagens de origem.
    folder_dirs = {path.name: path for path in DEFAULT_CUSTOM_DIRS}
    missing_images = 0
    for entry in cards.values():
        folder = entry.get("folder")
        file = entry.get("file")
        base = folder_dirs.get(folder)
        if base and not (base / file).is_file():
            missing_images += 1
            if missing_images <= 10:
                warnings.append(f"imagem ausente: {folder}/{file}")
    if missing_images > 10:
        warnings.append(f"... e mais {missing_images - 10} imagens ausentes")

    # 6) Relatório.
    print("Validação do mapeamento")
    print(f"- cartas: {len(cards)}")
    for status in ("matched", "review", "unmatched", "custom", "excluded"):
        print(f"  {status:9s}: {status_counts.get(status, 0)}")
    print(f"- aliases: {alias_count}")
    print(f"- cartas oficiais no catálogo: {len(official)}")

    if warnings:
        print(f"\nAvisos ({len(warnings)}):")
        for warning in warnings:
            print(f"  ! {warning}")
    if errors:
        print(f"\nErros ({len(errors)}):")
        for error in errors:
            print(f"  x {error}")
        return 1

    if args.strict and warnings:
        print("\nModo --strict: avisos contam como erro.")
        return 1

    print("\nOK: mapeamento consistente.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
