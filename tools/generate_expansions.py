#!/usr/bin/env python3
"""Gera a expansão caseira no formato do EDOPro.

Saída padrão em `expansions/`:
  - `cartas_caseiras.cdb`   banco SQLite com as cartas oficiais mapeadas,
                            usando nome/descrição em português;
  - `pics/<passcode>.png`   uma imagem por passcode (a "canônica");
  - `script/c<passcode>.lua`  copiado de `--scripts-dir`, se informado;
  - `custom_pending.json`   cartas anime-only sem equivalente oficial,
                            aguardando stats/efeito para entrar no CDB;
  - `manifest.json`         origem de cada carta, alternativas e pendências;
  - `README.md`             instruções de instalação.

As cartas anime-only não entram no `.cdb` por padrão porque ainda não têm
type/ATK/DEF. Preencha `--custom-data` (JSON) para incluí-las.

Formato de `custom_data`:
    {
      "armadilha do alcapao": {
        "type": 4, "atk": 0, "def": 0, "level": 0,
        "race": 0, "attribute": 0, "desc": "..."
      }
    }

Uso:
    python3 tools/generate_expansions.py
    python3 tools/generate_expansions.py --scripts-dir ~/ProjectIgnis/CardScripts
"""

from __future__ import annotations

import argparse
import json
import shutil
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ygo_common import (  # noqa: E402
    DEFAULT_CUSTOM_DIRS,
    normalize,
    read_jsonl,
    write_json,
)

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MAPPING = ROOT / "game" / "data" / "mapping"
DEFAULT_CARDS = ROOT / "game" / "data" / "cards"
DEFAULT_OUT = ROOT / "expansions"

DATAS_SQL = """
CREATE TABLE IF NOT EXISTS datas (
    id        INTEGER PRIMARY KEY,
    ot        INTEGER,
    alias     INTEGER,
    setcode   INTEGER,
    type      INTEGER,
    atk       INTEGER,
    def       INTEGER,
    level     INTEGER,
    race      INTEGER,
    attribute INTEGER,
    category  INTEGER
)
"""

TEXTS_SQL = """
CREATE TABLE IF NOT EXISTS texts (
    id    INTEGER PRIMARY KEY,
    name  TEXT,
    desc  TEXT,
    str1 TEXT, str2 TEXT, str3 TEXT, str4 TEXT, str5 TEXT, str6 TEXT,
    str7 TEXT, str8 TEXT, str9 TEXT, str10 TEXT, str11 TEXT, str12 TEXT,
    str13 TEXT, str14 TEXT, str15 TEXT, str16 TEXT
)
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mapping", type=Path, default=DEFAULT_MAPPING)
    parser.add_argument("--cards", type=Path, default=DEFAULT_CARDS)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument(
        "--scripts-dir",
        type=Path,
        default=None,
        help="Pasta CardScripts do ProjectIgnis (opcional)",
    )
    parser.add_argument(
        "--custom-data",
        type=Path,
        default=None,
        help="JSON com type/atk/def/level/race/attribute/desc das cartas anime-only",
    )
    parser.add_argument(
        "--custom-base",
        type=int,
        default=900000001,
        help="Primeiro passcode reservado para cartas anime-only",
    )
    parser.add_argument(
        "--no-images",
        action="store_true",
        help="Não copia imagens para expansions/pics",
    )
    return parser.parse_args()


def image_path(entry: dict, dirs: dict[str, Path]) -> Path | None:
    folder = dirs.get(entry.get("folder", ""))
    if not folder:
        return None
    path = folder / entry.get("file", "")
    return path if path.is_file() else None


def image_score(entry: dict) -> tuple:
    """Prefere PNG, nome curto e sem sufixo de cópia."""
    name = entry.get("name", "")
    lower = name.casefold()
    suffix_digit = 1 if name[-1:].isdigit() else 0
    copy = 1 if ("copia" in lower or "cópia" in lower) else 0
    ext = 0 if entry.get("file", "").lower().endswith(".png") else 1
    return (ext, copy, suffix_digit, len(name), name)


def numeric(value) -> int:
    return int(value) if isinstance(value, (int, float)) else 0


TYPE_SPELL = 0x2
TYPE_TRAP = 0x4
TYPE_EFFECT = 0x20
TYPE_FUSION = 0x40
TYPE_RITUAL = 0x80
TYPE_SYNCHRO = 0x2000
TYPE_XYZ = 0x800000
TYPE_LINK = 0x4000000
TYPE_PENDULUM = 0x1000000
SPECIAL_TYPES = (
    TYPE_EFFECT
    | TYPE_FUSION
    | TYPE_RITUAL
    | TYPE_SYNCHRO
    | TYPE_XYZ
    | TYPE_LINK
    | TYPE_PENDULUM
)

# Marca interna para localizar as cartas da expansão brasileira no construtor
# de decks. O formato do EDOPro comporta até quatro códigos de conjunto.
BRAZIL_SET_CODE = 0x7FFE


def add_setcode(value) -> int:
    setcode = numeric(value)
    for index in range(4):
        current = (setcode >> (16 * index)) & 0xFFFF
        if current == BRAZIL_SET_CODE:
            return setcode
        if current == 0:
            return setcode | (BRAZIL_SET_CODE << (16 * index))
    raise ValueError(f"não há espaço para o setcode BR: {setcode:#x}")

# Prioridade crescente: o último diretório encontrado vence.
SCRIPT_SUBDIRS = ("", "skill", "rush", "goat", "pre-release", "pre-errata", "unofficial", "official")


def needs_script(card: dict) -> bool:
    """Cartas normais sem efeito não precisam de script."""
    card_type = numeric(card.get("type"))
    return bool(card_type & (TYPE_SPELL | TYPE_TRAP | SPECIAL_TYPES))


def build_script_index(base: Path) -> dict[int, Path]:
    index: dict[int, Path] = {}
    for subdir in SCRIPT_SUBDIRS:
        folder = base / subdir if subdir else base
        if not folder.is_dir():
            continue
        for path in folder.glob("c*.lua"):
            stem = path.stem[1:]
            if stem.isdigit():
                index[int(stem)] = path
    return index


def build_cdb(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        path.unlink()
    con = sqlite3.connect(path)
    try:
        con.execute(DATAS_SQL)
        con.execute(TEXTS_SQL)
        for row in rows:
            con.execute(
                "INSERT OR REPLACE INTO datas "
                "(id, ot, alias, setcode, type, atk, def, level, race, attribute, category) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    row["id"],
                    numeric(row.get("ot")),
                    numeric(row.get("alias")),
                    numeric(row.get("setcode")),
                    numeric(row.get("type")),
                    numeric(row.get("atk")),
                    numeric(row.get("def")),
                    numeric(row.get("level")),
                    numeric(row.get("race")),
                    numeric(row.get("attribute")),
                    numeric(row.get("category")),
                ),
            )
            strings = row.get("strings", [])
            strings = (list(strings) + [""] * 16)[:16]
            con.execute(
                "INSERT OR REPLACE INTO texts "
                "(id, name, desc, str1, str2, str3, str4, str5, str6, str7, str8, "
                "str9, str10, str11, str12, str13, str14, str15, str16) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (row["id"], row.get("name", ""), row.get("desc", ""), *strings),
            )
        con.execute("CREATE INDEX IF NOT EXISTS idx_datas_id ON datas(id)")
        con.execute("CREATE INDEX IF NOT EXISTS idx_texts_id ON texts(id)")
        con.commit()
    finally:
        con.close()


def main() -> int:
    args = parse_args()
    mapping = json.loads(
        (args.mapping / "name_mapping.json").read_text(encoding="utf-8")
    )
    special = {}
    special_path = args.mapping / "special_cards.json"
    if special_path.is_file():
        special = json.loads(special_path.read_text(encoding="utf-8"))
    custom_data = {}
    if args.custom_data and args.custom_data.is_file():
        custom_data = json.loads(args.custom_data.read_text(encoding="utf-8"))

    official = {card["id"]: card for card in read_jsonl(args.cards / "official_cards.jsonl")}
    dirs = {path.name: path for path in DEFAULT_CUSTOM_DIRS}
    entries = list(mapping["cards"].values())

    matched: dict[int, list[dict]] = defaultdict(list)
    custom_entries: dict[str, list[dict]] = defaultdict(list)
    excluded = []
    for entry in entries:
        if entry["status"] == "matched":
            matched[entry["passcode"]].append(entry)
        elif entry["status"] == "custom":
            custom_entries[normalize(entry.get("matched_name") or entry.get("repaired", ""))].append(entry)
        elif entry["status"] == "excluded":
            excluded.append(entry)

    out = args.out
    pics_dir = out / "pics"
    script_dir = out / "script"
    out.mkdir(parents=True, exist_ok=True)
    if not args.no_images:
        pics_dir.mkdir(parents=True, exist_ok=True)
    if args.scripts_dir:
        script_dir.mkdir(parents=True, exist_ok=True)
    script_index = build_script_index(args.scripts_dir) if args.scripts_dir else {}

    cdb_rows: list[dict] = []
    manifest_cards: list[dict] = []
    missing_images: list[int] = []
    missing_scripts: list[int] = []
    missing_scripts_required: list[int] = []
    copied_images = 0
    copied_scripts = 0

    for passcode, group in sorted(matched.items()):
        official_card = official.get(passcode)
        if not official_card:
            continue
        chosen = sorted(group, key=image_score)[0]
        source = image_path(chosen, dirs)
        if args.no_images:
            source = None
        if source is None:
            missing_images.append(passcode)
        else:
            destination = pics_dir / f"{passcode}{source.suffix.lower()}"
            if not destination.exists():
                shutil.copy2(source, destination)
                copied_images += 1

        if args.scripts_dir:
            script = script_index.get(passcode)
            if not script:
                # Artes alternativas usam `alias` no .cdb e compartilham o
                # script da carta original.
                alias = numeric(official_card.get("alias"))
                if alias and alias != passcode:
                    script = script_index.get(alias)
            if script:
                shutil.copy2(script, script_dir / f"c{passcode}.lua")
                copied_scripts += 1
            else:
                missing_scripts.append(passcode)
                if needs_script(official_card):
                    missing_scripts_required.append(passcode)

        cdb_rows.append(
            {
                "id": passcode,
                "name": official_card.get("name", ""),
                "desc": official_card.get("desc", ""),
                "ot": official_card.get("ot"),
                "alias": official_card.get("alias"),
                "setcode": add_setcode(official_card.get("setcode")),
                "type": official_card.get("type"),
                "atk": official_card.get("atk"),
                "def": official_card.get("def"),
                "level": official_card.get("level"),
                "race": official_card.get("race"),
                "attribute": official_card.get("attribute"),
                "category": official_card.get("category"),
            }
        )
        manifest_cards.append(
            {
                "passcode": passcode,
                "name": official_card.get("name", ""),
                "name_en": official_card.get("name_en", ""),
                "image": destination.name if source else None,
                "alternates": sorted({e["file"] for e in group} - {chosen["file"]}),
                "sources": sorted({f"{e['folder']}/{e['file']}" for e in group}),
            }
        )

    # Cartas anime-only: ids determinísticos e manifesto de pendências.
    custom_pending = []
    for offset, (key, group) in enumerate(sorted(custom_entries.items())):
        passcode = args.custom_base + offset
        info = (
            special.get("anime_only", {}).get(key)
            or special.get("anime_only", {}).get(normalize(group[0].get("repaired", "")))
            or {}
        )
        data = custom_data.get(key, {})
        chosen = sorted(group, key=image_score)[0]
        source = image_path(chosen, dirs)
        if source and not args.no_images:
            pics_dir.mkdir(parents=True, exist_ok=True)
            destination = pics_dir / f"{passcode}{source.suffix.lower()}"
            if not destination.exists():
                shutil.copy2(source, destination)
                copied_images += 1
        item = {
            "proposed_passcode": passcode,
            "name": info.get("name") or group[0].get("repaired", ""),
            "name_en": info.get("name_en") or group[0].get("official_name_en", ""),
            "note": info.get("note", ""),
            "sources": sorted({f"{e['folder']}/{e['file']}" for e in group}),
            "has_data": bool(data),
            "data": data or None,
        }
        custom_pending.append(item)
        if data:
            cdb_rows.append(
                {
                    "id": passcode,
                    "name": item["name"],
                    "desc": data.get("desc", ""),
                    "setcode": add_setcode(data.get("setcode")),
                    "type": data.get("type", 0),
                    "atk": data.get("atk", 0),
                    "def": data.get("def", 0),
                    "level": data.get("level", 0),
                    "race": data.get("race", 0),
                    "attribute": data.get("attribute", 0),
                    "ot": data.get("ot", 0),
                }
            )
            manifest_cards.append(
                {
                    "passcode": passcode,
                    "name": item["name"],
                    "name_en": item["name_en"],
                    "image": f"{passcode}{source.suffix.lower()}" if source else None,
                    "alternates": [],
                    "sources": item["sources"],
                    "custom": True,
                }
            )

    cdb_path = out / "cartas_caseiras.cdb"
    build_cdb(cdb_path, cdb_rows)

    if not args.no_images:
        extras = {
            path.name
            for path in pics_dir.iterdir()
            if path.is_file() and path.stem.isdigit()
            and int(path.stem) not in matched
            and not (args.custom_base <= int(path.stem) < args.custom_base + len(custom_entries))
        }
        for name in extras:
            (pics_dir / name).unlink(missing_ok=True)

    manifest = {
        "generated_by": "tools/generate_expansions.py",
        "cdb": cdb_path.name,
        "counts": {
            "matched_cards": len(matched),
            "cdb_rows": len(cdb_rows),
            "custom_pending": len(custom_pending),
            "custom_in_cdb": sum(1 for item in custom_pending if item["has_data"]),
            "excluded_images": len(excluded),
            "copied_images": copied_images,
            "copied_scripts": copied_scripts,
            "missing_images": len(missing_images),
            "missing_scripts": len(missing_scripts),
            "missing_scripts_required": len(missing_scripts_required),
        },
        "missing_images": missing_images,
        "missing_scripts": missing_scripts[:200],
        "missing_scripts_required": missing_scripts_required[:500],
        "cards": manifest_cards,
    }
    write_json(out / "manifest.json", manifest)
    write_json(out / "custom_pending.json", custom_pending)

    readme = f"""# Expansão Cartas Caseiras (EDOPro)

Gerado por `tools/generate_expansions.py`.

## Conteúdo

- `cartas_caseiras.cdb` — {len(cdb_rows)} cartas com nome/descrição em português.
- `pics/` — {copied_images} imagens nomeadas por passcode.
- `script/` — {copied_scripts} scripts Lua copiados.
- `custom_pending.json` — {len(custom_pending)} cartas anime-only sem stats/efeito.
- `manifest.json` — origem de cada carta e pendências.

## Instalação

1. Copie `cartas_caseiras.cdb` para a pasta `expansions/` do EDOPro.
2. Copie `pics/` para `expansions/pics/`.
3. Se houver scripts, copie `script/` para `expansions/script/`.
4. Ative a expansão no jogo.

Cartas anime-only só entram no `.cdb` depois de preencher
`--custom-data` com type/ATK/DEF/level/race/attribute/desc.
"""
    (out / "README.md").write_text(readme, encoding="utf-8")

    print("Expansão gerada")
    print(f"- cartas casadas:     {len(matched)}")
    print(f"- linhas no .cdb:     {len(cdb_rows)}")
    print(f"- imagens copiadas:   {copied_images}")
    print(f"- scripts copiados:   {copied_scripts}")
    print(f"- anime-only pendente:{len(custom_pending):>4}")
    if missing_images:
        print(f"- sem imagem:         {len(missing_images)}")
    if args.scripts_dir and missing_scripts:
        print(f"- sem script:         {len(missing_scripts)} "
              f"({len(missing_scripts_required)} exigem script)")
    print(f"Saída: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
