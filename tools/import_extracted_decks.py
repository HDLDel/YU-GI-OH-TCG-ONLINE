#!/usr/bin/env python3
"""Converte os decks extraídos em arquivos .ydk do EDOPro."""

from __future__ import annotations

import json
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ygo_common import normalize, repair, repair_variants  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "YU-GI-OH COMPLETO/cartascaseiras_yugioh_decks-extracted"
OUTPUT = ROOT / "deck"
FOLDERS = (
    "cartascaseiras_yugioh_classicas_todas",
    "cartascaseiras_yugioh_modernas_todas",
)


def clean_forms(stem: str) -> set[str]:
    forms: set[str] = set()
    for variant in repair_variants(stem, max_variants=64):
        value = variant
        for _ in range(3):
            value = re.sub(r"\s*-\s*c[oó]pia(?:\s*\(\d+\))?\s*$", "", value, flags=re.I)
            value = re.sub(r"\s*\(\d+\)\s*$", "", value)
        forms.add(normalize(value))
        forms.add(normalize(re.sub(r"\d+$", "", value)))
    return {form for form in forms if form}


def build_index() -> dict[str, int]:
    mapping = json.loads((ROOT / "data/mapping/name_mapping.json").read_text(encoding="utf-8"))["cards"]
    index: dict[str, int] = {}
    for entry in mapping.values():
        if entry.get("status") != "matched":
            continue
        code = int(entry["passcode"])
        for name in (entry.get("file", ""), entry.get("repaired", ""), entry.get("matched_name", "")):
            if name:
                index.setdefault(normalize(Path(name).stem), code)
    return index


def find_code(path: Path, index: dict[str, int]) -> int | None:
    for form in clean_forms(path.stem):
        if form in index:
            return index[form]
    return None


def decoded_name(name: str) -> str:
    return urllib.parse.unquote_plus(name).strip()


def is_token_dir(path: Path) -> bool:
    text = path.name.casefold()
    return any(token in text for token in ("token", "ficha", "fichas", "tokens"))


def is_extra_dir(path: Path) -> bool:
    text = path.name.casefold()
    return any(token in text for token in ("extra", "fus", "fusão", "fusа"))


def write_deck(path: Path, main: list[int], extra: list[int]) -> None:
    lines = ["#created by YU-GI-OH TCG-ONLINE", "#main"]
    lines.extend(str(code) for code in main)
    lines.append("#extra")
    lines.extend(str(code) for code in extra)
    lines.append("!side")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    index = build_index()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    created = 0
    missing: dict[str, list[str]] = {}

    for group in sorted(SOURCE.iterdir()):
        if not group.is_dir() or group.name == "Yu-Gi-Oh-HD":
            continue
        deck_dirs = [
            path for path in group.iterdir()
            if path.is_dir() and any(p.suffix.lower() == ".png" for p in path.iterdir())
        ]
        if not deck_dirs:
            continue
        deck_dir = deck_dirs[0]
        main_codes: list[int] = []
        extra_codes: list[int] = []
        missing_files: list[str] = []

        for card in sorted(deck_dir.iterdir()):
            if card.suffix.lower() != ".png" or card.stem == "0":
                continue
            code = find_code(card, index)
            if code is None:
                missing_files.append(card.name)
            else:
                main_codes.append(code)

        for subdir in deck_dir.rglob("*"):
            if not subdir.is_dir() or is_token_dir(subdir) or not is_extra_dir(subdir):
                continue
            for card in sorted(subdir.iterdir()):
                if card.suffix.lower() != ".png" or card.stem == "0":
                    continue
                code = find_code(card, index)
                if code is None:
                    missing_files.append(card.name)
                else:
                    extra_codes.append(code)

        output_name = "BR - " + repair(decoded_name(deck_dir.name))
        output_name = re.sub(r"[\\/:*?\"<>|]", "_", output_name)
        write_deck(OUTPUT / f"{output_name}.ydk", main_codes, extra_codes)
        created += 1
        if missing_files:
            missing[output_name] = sorted(set(missing_files))

    print(f"Decks criados: {created}")
    print(f"Cartas sem passcode no mapeamento: {sum(len(v) for v in missing.values())}")
    for name, files in missing.items():
        print(f"- {name}: {', '.join(files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
