# Expansão Cartas Caseiras (EDOPro)

Gerado por `tools/generate_expansions.py`.

## Conteúdo

- `cartas_caseiras.cdb` — 2231 cartas com nome/descrição em português.
- `pics/` — 0 imagens nomeadas por passcode.
- `script/` — 0 scripts Lua copiados.
- `custom_pending.json` — 5 cartas anime-only sem stats/efeito.
- `manifest.json` — origem de cada carta e pendências.

## Instalação

1. Copie `cartas_caseiras.cdb` para a pasta `expansions/` do EDOPro.
2. Copie `pics/` para `expansions/pics/`.
3. Se houver scripts, copie `script/` para `expansions/script/`.
4. Ative a expansão no jogo.

Cartas anime-only só entram no `.cdb` depois de preencher
`--custom-data` com type/ATK/DEF/level/race/attribute/desc.
