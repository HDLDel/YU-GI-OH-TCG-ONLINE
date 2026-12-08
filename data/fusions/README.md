# Dados de Fusão/Ritual (uso pelo jogo)

Arquivos prontos para o jogo consumir ao realizar fusões/rituais.

## Arquivos

- `classic_recipes.json` — receitas DM/GX (curado). Campos principais:
  - `fusions[]`: `{id, result, materials[], spell, era, result_image, material_images[]}`
  - `rituals[]`: `{id, result, materials[], ritual_spell, era, result_image, ritual_spell_image}`
- `fusion_aliases.json` — nomes das receitas -> passcode oficial (inclui notas
  para materiais variáveis/ambíguos).
- `classic_recipes_resolved.json` — as mesmas receitas com passcodes e status
  (`valid`/`partial`/`invalid`); gerado por `tools/generate_fusion_scripts.py`.
- `RECIPES_REPORT.md` — relatório legível das pendências.
- `reference_scripts/` — `Fusion.AddProcMix(...)` para fusões sem efeito.
  **Não substituem** os scripts oficiais de `CardScripts`.
- `forbidden_memories_pair_index.json` — índice completo FM (PS1), lookup O(1):
  - `cards`: mapa `id -> nome`
  - `pairs`: mapa `"minId+maxId" -> resultId` (25.131 pares)
- `index.json` — manifesto.

## Como usar (exemplo)

### Clássico (por passcode, recomendado para o jogo)
```js
const db = require('./classic_recipes_resolved.json');
function findFusion(materialIds) {
  const key = [...materialIds].map(String).sort().join('|');
  return db.fusions.find(f =>
    f.materials.map(m => m.passcode).filter(Boolean).sort().join('|') === key
  );
}
```

### Por nome (lista curada original)
```js
const db = require('./classic_recipes.json');
function findFusion(materialNames) {
  const key = [...materialNames].sort().join('|').toLowerCase();
  return db.fusions.find(f => [...f.materials].sort().join('|').toLowerCase() === key);
}
```

### Forbidden Memories (por par de IDs)
```js
const fm = require('./forbidden_memories_pair_index.json');
function fuse(aId, bId) {
  const [x,y] = [Number(aId), Number(bId)].sort((m,n)=>m-n);
  const resultId = fm.pairs[`${x}+${y}`];
  return resultId ? { id: resultId, name: fm.cards[String(resultId)] } : null;
}
```

## Observação
- DM/GX é lista curada (não exaustiva). FM é completo (fonte: Solumin/YGO-FM-FusionCalc).
- Referências completas em `docs/lists/`.
