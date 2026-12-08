#!/usr/bin/env python3
"""Corrige mojibake nos nomes das imagens das cartas caseiras."""

from __future__ import annotations

import csv
import json
import os
import re
import uuid
from pathlib import Path

from ygo_common import repair


ROOT = Path(__file__).resolve().parent.parent
CARD_ROOTS = [
    ROOT / "YU-GI-OH COMPLETO/cartascaseiras_yugioh_classicas_todas",
    ROOT / "YU-GI-OH COMPLETO/cartascaseiras_yugioh_modernas_todas",
]
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}


def unique_name(stem: str, suffix: str, number: int) -> str:
    return f"{stem} ({number}){suffix}"


def make_plan():
    plan = {}
    for root in CARD_ROOTS:
        files = sorted(
            p for p in root.iterdir()
            if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
        )
        groups = {}
        for path in files:
            desired = repair(path.stem) + path.suffix
            groups.setdefault(desired, []).append(path)
        for desired, group in groups.items():
            # Mantém o arquivo já correto como o nome principal quando existir.
            group.sort(key=lambda p: (p.name != desired, p.name))
            for index, path in enumerate(group, start=1):
                target = desired if index == 1 else unique_name(
                    Path(desired).stem, Path(desired).suffix, index
                )
                plan[f"{root.name}/{path.name}"] = f"{root.name}/{target}"
    return plan


def update_json(path: Path, plan: dict[str, str]) -> None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return

    def visit(value):
        if isinstance(value, dict):
            if "folder" in value and "file" in value:
                old = f"{value['folder']}/{value['file']}"
                if old in plan:
                    value["file"] = plan[old].split("/", 1)[1]
            for key, item in list(value.items()):
                if isinstance(key, str) and key in plan:
                    value[plan[key]] = value.pop(key)
                value_key = plan.get(key, key)
                value[value_key] = visit(value[value_key])
        elif isinstance(value, list):
            for index, item in enumerate(value):
                value[index] = visit(item)
        elif isinstance(value, str):
            for old, new in plan.items():
                value = value.replace(old, new)
                value = value.replace(
                    f"/home/del/Downloads/YU-GI-OH COMPLETO/{old}",
                    f"/home/del/Downloads/YU-GI-OH COMPLETO/{new}",
                )
        return value

    visit(data)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update_text(path: Path, plan: dict[str, str]) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return
    original = text
    for old, new in plan.items():
        text = text.replace(old, new)
        text = text.replace(f"/home/del/Downloads/YU-GI-OH COMPLETO/{old}",
                            f"/home/del/Downloads/YU-GI-OH COMPLETO/{new}")
    # CSVs store folder and filename in separate columns.
    if path.suffix.lower() == ".csv":
        lines = []
        for line in text.splitlines(keepends=True):
            for old, new in plan.items():
                folder, filename = old.split("/", 1)
                if folder in line:
                    line = line.replace(filename, new.split("/", 1)[1])
            lines.append(line)
        text = "".join(lines)
    if text != original:
        path.write_text(text, encoding="utf-8")


def main() -> None:
    plan = make_plan()
    changes = {old: new for old, new in plan.items() if old != new}

    # Duas fases evitam colisões entre nomes antigos e nomes já corrigidos.
    temporary = {}
    for old, new in changes.items():
        folder, filename = old.split("/", 1)
        source = next(root / filename for root in CARD_ROOTS if root.name == folder)
        tmp = source.with_name(f".rename-{uuid.uuid4().hex}{source.suffix}")
        os.replace(source, tmp)
        temporary[tmp] = source.with_name(new.split("/", 1)[1])
    for tmp, target in temporary.items():
        os.replace(tmp, target)

    text_roots = [ROOT / "data", ROOT / "expansions", ROOT / "docs"]
    for base in text_roots:
        for path in base.rglob("*"):
            if path.is_file() and path.suffix.lower() in {".json", ".csv", ".md", ".txt"}:
                if path.name not in {"repair_custom_card_filenames.py"}:
                    if path.suffix.lower() == ".json":
                        update_json(path, plan)
                    else:
                        update_text(path, plan)

    print(f"Arquivos analisados: {len(plan)}")
    print(f"Arquivos renomeados: {len(changes)}")
    print(f"Arquivos mantidos/corrigidos sem movimento: {len(plan) - len(changes)}")


if __name__ == "__main__":
    main()
