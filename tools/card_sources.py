"""Carregamento e mesclagem de fontes de cartas oficiais.

Fontes suportadas:
  - `.cdb` do EDOPro (SQLite): tabelas `datas` + `texts`.
  - Dumps JSON da API do YGOPRODeck (pt/en).

A ordem importa: a primeira fonte que trouxer um `id` define o nome principal.
As seguintes só completam campos vazios.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Iterable

FIELDS = (
    "id",
    "aliases",
    "name",
    "name_en",
    "desc",
    "type",
    "atk",
    "def",
    "level",
    "race",
    "attribute",
    "ot",
    "alias",
    "setcode",
    "category",
    "source",
)


def load_cdb(path: Path) -> list[dict]:
    """Lê um `.cdb` do EDOPro (SQLite)."""
    if not path.is_file():
        raise FileNotFoundError(path)
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        rows = con.execute(
            """
            SELECT d.id, t.name, t.desc, d.type, d.atk, d.def, d.level,
                   d.race, d.attribute, d.ot, d.alias, d.setcode, d.category
            FROM datas d
            LEFT JOIN texts t ON t.id = d.id
            """
        ).fetchall()
    finally:
        con.close()

    cards = []
    for row in rows:
        (cid, name, desc, ctype, atk, def_, level, race, attribute,
         ot, alias, setcode, category) = row
        cards.append(
            {
                "id": cid,
                "name": name or "",
                "name_en": "",
                "desc": desc or "",
                "type": ctype,
                "atk": atk,
                "def": def_,
                "level": level,
                "race": race,
                "attribute": attribute,
                "ot": ot,
                "alias": alias,
                "setcode": setcode,
                "category": category,
                "source": path.name,
            }
        )
    return cards


def load_ygoprodeck(path: Path) -> list[dict]:
    """Lê um dump JSON do YGOPRODeck (pt ou en)."""
    if not path.is_file():
        return []
    with path.open("r", encoding="utf-8") as fh:
        payload = json.load(fh)
    raw = payload.get("data", payload)
    cards = []
    for card in raw:
        cards.append(
            {
                "id": card["id"],
                "name": card.get("name", ""),
                "name_en": card.get("name_en", "") if "name_en" in card else card.get("name", ""),
                "desc": card.get("desc", ""),
                "type": None,
                "atk": card.get("atk"),
                "def": card.get("def"),
                "level": card.get("level"),
                "race": card.get("race", ""),
                "attribute": card.get("attribute", ""),
                "ot": None,
                "alias": None,
                "setcode": None,
                "category": None,
                "source": path.name,
                "ygoprodeck_type": card.get("type", ""),
                "frame_type": card.get("frameType", ""),
            }
        )
    return cards


def merge_official(sources: Iterable[list[dict]]) -> list[dict]:
    """Mescla fontes por `id`, preservando o nome da primeira fonte."""
    merged: dict[int, dict] = {}
    order: list[int] = []

    for source in sources:
        for card in source:
            cid = card["id"]
            if cid not in merged:
                merged[cid] = dict(card)
                merged[cid].setdefault("aliases", [])
                order.append(cid)
                continue
            current = merged[cid]
            for field in FIELDS:
                if field in ("id", "name", "source"):
                    continue
                value = card.get(field)
                if value not in (None, "", 0) and current.get(field) in (None, "", 0):
                    current[field] = value
            # `name_en` pode vir de qualquer fonte, mas não sobrescreve um valor real.
            if not current.get("name_en") and card.get("name_en"):
                current["name_en"] = card["name_en"]

            # Guarda nomes alternativos (ex.: PT do CDB + PT do YGOPRODeck).
            aliases = current.setdefault("aliases", [])
            known = {alias["name"] for alias in aliases}
            known.add(current.get("name", ""))
            for alias_name in [card.get("name"), card.get("name_en")]:
                if alias_name and alias_name not in known:
                    aliases.append({"name": alias_name, "source": card.get("source", "")})
                    known.add(alias_name)

    cards = [merged[cid] for cid in order]
    cards.sort(key=lambda c: c["id"])
    return cards
