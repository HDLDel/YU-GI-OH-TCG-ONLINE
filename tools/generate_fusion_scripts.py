#!/usr/bin/env python3
"""Resolve as receitas clássicas para passcodes e gera scripts de fusão.

Entrada:
  - `game/data/fusions/classic_recipes.json`   receitas curadas (nomes PT/EN)
  - `game/data/fusions/fusion_aliases.json`    nomes -> passcode verificado
  - `game/data/cards/official_cards.jsonl`     catálogo oficial
  - `game/data/mapping/name_mapping.json`      fallback para nomes já mapeados

Saída:
  - `game/data/fusions/classic_recipes_resolved.json`
        receitas com passcodes, status (`valid`/`partial`/`invalid`) e issues.
  - `game/data/fusions/RECIPES_REPORT.md`
        relatório legível com pendências.
  - `game/data/fusions/reference_scripts/c<id>.lua`
        `Fusion.AddProcMix(...)` para fusões válidas de monstros sem efeito.
        São scripts de REFERÊNCIA: não substituem os scripts oficiais.

Regras de status:
  - `valid`    resultado e materiais resolvidos; carta é do tipo correto.
  - `partial`  resultado ok, mas falta resolver material/magia não descritiva.
  - `invalid`  resultado não é monstro de fusão/ritual, ou não foi resolvido.

Uso:
    python3 tools/generate_fusion_scripts.py
    python3 tools/generate_fusion_scripts.py --no-scripts
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ygo_common import normalize, read_jsonl, write_json  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_FUSIONS = ROOT / "game" / "data" / "fusions"
DEFAULT_CARDS = ROOT / "game" / "data" / "cards"
DEFAULT_MAPPING = ROOT / "game" / "data" / "mapping"

FUSION_BIT = 0x40
RITUAL_BIT = 0x80
MONSTER_BIT = 0x1
EFFECT_BIT = 0x20

DESCRIPTIVE = re.compile(r"^\(|vari[aá]vel|especial|/| \+ ", re.IGNORECASE)
PLACEHOLDER = re.compile(r"^\(")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fusions", type=Path, default=DEFAULT_FUSIONS)
    parser.add_argument("--cards", type=Path, default=DEFAULT_CARDS)
    parser.add_argument("--mapping", type=Path, default=DEFAULT_MAPPING)
    parser.add_argument(
        "--no-scripts",
        action="store_true",
        help="Só resolve e relata; não gera reference_scripts/",
    )
    return parser.parse_args()


def build_index(official: list[dict], mapping: dict) -> tuple[dict[int, dict], dict[str, int]]:
    by_id: dict[int, dict] = {}
    index: dict[str, int] = {}

    for card in official:
        if not card.get("id"):
            continue
        by_id[card["id"]] = card
        names = [card.get("name", ""), card.get("name_en", "")]
        names += [alias.get("name", "") for alias in card.get("aliases", [])]
        for name in names:
            if name:
                index.setdefault(normalize(name), card["id"])

    for entry in mapping.get("cards", {}).values():
        if entry.get("status") != "matched" or not entry.get("passcode"):
            continue
        for name in (entry.get("repaired"), entry.get("base_name"), entry.get("name")):
            if name:
                index.setdefault(normalize(name), entry["passcode"])

    return by_id, index


def make_resolver(aliases: dict, index: dict[str, int], by_id: dict[int, dict]):
    alias_names = {
        normalize(name): passcode
        for name, passcode in aliases.get("names", {}).items()
    }
    unresolved_notes = {
        normalize(name): note for name, note in aliases.get("unresolved", {}).items()
    }

    def resolve(name: str) -> dict:
        key = normalize(name)
        if key in unresolved_notes:
            return {
                "input": name,
                "passcode": None,
                "status": "unresolved",
                "reason": unresolved_notes[key],
            }
        if key in alias_names:
            passcode = alias_names[key]
            if passcode is None:
                return {
                    "input": name,
                    "passcode": None,
                    "status": "unresolved",
                    "reason": "sem equivalente oficial",
                }
            card = by_id.get(passcode)
            if not card:
                return {
                    "input": name,
                    "passcode": passcode,
                    "status": "invalid",
                    "reason": f"passcode {passcode} não existe no catálogo",
                }
            return {
                "input": name,
                "passcode": passcode,
                "name": card.get("name", ""),
                "name_en": card.get("name_en", ""),
                "type": card.get("type"),
                "status": "resolved",
                "method": "alias",
            }
        passcode = index.get(key)
        if passcode is not None and passcode in by_id:
            card = by_id[passcode]
            return {
                "input": name,
                "passcode": passcode,
                "name": card.get("name", ""),
                "name_en": card.get("name_en", ""),
                "type": card.get("type"),
                "status": "resolved",
                "method": "catalog",
            }
        return {
            "input": name,
            "passcode": None,
            "status": "unresolved",
            "reason": "não encontrado no catálogo nem nos aliases",
        }

    return resolve, unresolved_notes


def is_fusion(card: dict | None) -> bool:
    return bool(card and (card.get("type") or 0) & FUSION_BIT)


def is_ritual_monster(card: dict | None) -> bool:
    return bool(card and (card.get("type") or 0) & RITUAL_BIT)


def is_ritual_spell(card: dict | None) -> bool:
    return bool(card and (card.get("type") or 0) & RITUAL_BIT)


def resolve_recipe(recipe: dict, resolve, by_id: dict[int, dict]) -> dict:
    result = resolve(recipe.get("result", ""))
    materials = [resolve(name) for name in recipe.get("materials", [])]
    spell = resolve(recipe.get("spell") or recipe.get("ritual_spell") or "")
    issues: list[str] = []
    status = "valid"

    if result["status"] != "resolved":
        status = "invalid"
        issues.append(f"resultado não resolvido: {result.get('reason', '')}")
        result_card = None
    else:
        result_card = by_id.get(result["passcode"])
        if recipe.get("type") == "fusion":
            if not is_fusion(result_card):
                status = "invalid"
                issues.append("resultado não é Monstro de Fusão no catálogo")
        elif recipe.get("type") == "ritual":
            if not is_ritual_monster(result_card):
                status = "invalid"
                issues.append("resultado não é Monstro de Ritual no catálogo")
            if spell["status"] != "resolved":
                status = "invalid" if status == "invalid" else "partial"
                issues.append("magia de ritual não resolvida")
            else:
                spell_card = by_id.get(spell["passcode"])
                if not is_ritual_spell(spell_card):
                    status = "invalid" if status == "invalid" else "partial"
                    issues.append("magia resolvida não é Magia de Ritual")

    unresolved_materials = [
        m
        for m in materials
        if m["status"] != "resolved" and not PLACEHOLDER.match(m["input"])
    ]
    if unresolved_materials:
        if status == "valid":
            status = "partial"
        for material in unresolved_materials:
            if material["status"] == "unresolved" and "reason" in material:
                issues.append(f"material não resolvido: {material['input']} — {material['reason']}")
            elif material["status"] == "invalid":
                issues.append(f"material inválido: {material['input']} — {material.get('reason', '')}")

    if spell["status"] == "unresolved" and not DESCRIPTIVE.search(spell["input"]):
        if status == "valid":
            status = "partial"
        issues.append(f"magia não resolvida: {spell['input']}")

    return {
        "id": recipe.get("id"),
        "type": recipe.get("type"),
        "era": recipe.get("era"),
        "result": result,
        "materials": materials,
        "spell": spell,
        "status": status,
        "issues": issues,
        "notes": recipe.get("notes", ""),
    }


def lua_script(recipe: dict, resolved: dict) -> str:
    result = resolved["result"]
    materials = [str(m["passcode"]) for m in resolved["materials"] if m["passcode"]]
    args = ",".join(materials)
    source = ", ".join(m["input"] for m in resolved["materials"])
    spell = resolved["spell"]
    spell_line = (
        f"-- Magia de referência: {spell.get('name')} ({spell.get('passcode')})"
        if spell.get("passcode")
        else f"-- Magia de referência: {spell.get('input')}"
    )
    return f"""-- Gerado por tools/generate_fusion_scripts.py a partir de classic_recipes.json.
-- Receita {recipe.get('id')}: {resolved['result']['input']}
-- Materiais: {source}
{spell_line}
--
-- ATENÇÃO: este é um script de REFERÊNCIA para um monstro de fusão sem efeito.
-- Não sobrescreva o script oficial de CardScripts sem revisar os efeitos da carta.
local s,id=GetID()
function s.initial_effect(c)
    c:EnableReviveLimit()
    Fusion.AddProcMix(c,true,true,{args})
end
"""


def main() -> int:
    args = parse_args()
    recipes = json.loads((args.fusions / "classic_recipes.json").read_text(encoding="utf-8"))
    aliases = json.loads((args.fusions / "fusion_aliases.json").read_text(encoding="utf-8"))
    official = list(read_jsonl(args.cards / "official_cards.jsonl"))
    mapping = json.loads((args.mapping / "name_mapping.json").read_text(encoding="utf-8"))

    by_id, index = build_index(official, mapping)
    resolve, _ = make_resolver(aliases, index, by_id)

    resolved_fusions = [resolve_recipe(r, resolve, by_id) for r in recipes.get("fusions", [])]
    resolved_rituals = [resolve_recipe(r, resolve, by_id) for r in recipes.get("rituals", [])]
    all_recipes = resolved_fusions + resolved_rituals

    counts = {"valid": 0, "partial": 0, "invalid": 0}
    for recipe in all_recipes:
        counts[recipe["status"]] += 1

    # Resultados repetidos (duas receitas para a mesma carta) e auto-fusão.
    seen: dict[int, str] = {}
    duplicates = []
    self_fusions = []
    for recipe in all_recipes:
        pid = recipe["result"].get("passcode")
        if pid:
            if pid in seen:
                duplicates.append((seen[pid], recipe["id"], pid))
            else:
                seen[pid] = recipe["id"]
        for material in recipe["materials"]:
            if pid and material.get("passcode") == pid:
                self_fusions.append((recipe["id"], pid))

    payload = {
        "version": 1,
        "generated_by": "tools/generate_fusion_scripts.py",
        "source": "classic_recipes.json + fusion_aliases.json",
        "counts": {
            **counts,
            "total": len(all_recipes),
            "fusions": len(resolved_fusions),
            "rituals": len(resolved_rituals),
            "duplicate_results": len(duplicates),
            "self_fusions": len(self_fusions),
        },
        "duplicates": duplicates,
        "self_fusions": self_fusions,
        "fusions": resolved_fusions,
        "rituals": resolved_rituals,
    }
    write_json(args.fusions / "classic_recipes_resolved.json", payload)

    scripts_dir = args.fusions / "reference_scripts"
    generated = []
    if not args.no_scripts:
        scripts_dir.mkdir(parents=True, exist_ok=True)
        for old in scripts_dir.glob("c*.lua"):
            old.unlink()
        for recipe, resolved in zip(recipes.get("fusions", []), resolved_fusions):
            card = by_id.get(resolved["result"].get("passcode"))
            if resolved["status"] != "valid" or not card:
                continue
            if is_fusion(card) and not ((card.get("type") or 0) & EFFECT_BIT):
                path = scripts_dir / f"c{card['id']}.lua"
                path.write_text(lua_script(recipe, resolved), encoding="utf-8")
                generated.append(card["id"])

    def line(recipe: dict) -> str:
        result = recipe["result"]
        name = result.get("name") or result.get("input")
        pid = result.get("passcode")
        label = f"{name} (`{pid}`)" if pid else f"{name} (sem passcode)"
        extra = f" — {'; '.join(recipe['issues'])}" if recipe["issues"] else ""
        return f"- [{recipe['status']}] {recipe['id']}: {label}{extra}"

    def section(title: str, items: list[dict]) -> list[str]:
        lines = [f"## {title}", ""]
        if not items:
            lines.append("- Nenhuma.")
        for item in items:
            lines.append(line(item))
        lines.append("")
        return lines

    report = [
        "# Receitas de fusão e ritual — resolução para passcodes",
        "",
        "Gerado por `tools/generate_fusion_scripts.py`.",
        "",
        "## Resumo",
        "",
        f"- Receitas totais: **{len(all_recipes)}** "
        f"({len(resolved_fusions)} fusões + {len(resolved_rituals)} rituais)",
        f"- Válidas: **{counts['valid']}**",
        f"- Parciais: **{counts['partial']}**",
        f"- Inválidas: **{counts['invalid']}**",
        f"- Scripts de referência gerados: **{len(generated)}**",
        "",
        "> Os scripts em `reference_scripts/` são apenas para monstros de fusão "
        "sem efeito. O EDOPro já usa os scripts oficiais de `CardScripts`; "
        "não sobrescreva esses arquivos sem revisar.",
        "",
    ]
    if duplicates:
        report += ["## Resultados repetidos", ""]
        for first, second, pid in duplicates:
            report.append(f"- `{first}` e `{second}` apontam para `{pid}`")
        report.append("")
    if self_fusions:
        report += ["## Materiais iguais ao resultado", ""]
        for recipe_id, pid in self_fusions:
            report.append(f"- `{recipe_id}` usa `{pid}` como material")
        report.append("")

    report += section("Receitas válidas", [r for r in all_recipes if r["status"] == "valid"])
    report += section("Receitas parciais", [r for r in all_recipes if r["status"] == "partial"])
    report += section("Receitas inválidas", [r for r in all_recipes if r["status"] == "invalid"])
    (args.fusions / "RECIPES_REPORT.md").write_text("\n".join(report), encoding="utf-8")

    print("Receitas resolvidas")
    print(f"- total:    {len(all_recipes)}")
    print(f"- válidas:  {counts['valid']}")
    print(f"- parciais: {counts['partial']}")
    print(f"- inválidas:{counts['invalid']}")
    print(f"- scripts de referência: {len(generated)}")
    print(f"Saída: {args.fusions}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
