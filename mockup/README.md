# Prévia visual do novo tema

Este diretório contém um **mockup nativo em Irrlicht** da nova pele do EDOPro.

> **Regra do projeto:** a refatoração visual mexe **apenas na aparência**.
> Posições, tamanhos e fluxo das telas continuam iguais aos do jogo real.

Por isso o mockup reproduz o **mesmo menu principal** do EDOPro, com as mesmas
coordenadas de `gframe/game.cpp`:

- Base de layout `1024 x 640` (igual ao `env->getRootGUIElement()`).
- Janela do menu em `x = 510 ± mainMenuWidth/2`, `y = 200..450`.
- `mainMenuWidth = max(280, largura do título de versão + 15)`.
- Botões `260 x 30` na base, espaçamento vertical de `35`, começando em `y = 30`.
- Barra de menu superior (`Repositórios`, `Sobre`, `Versão`).
- Botão de configurações `30 x 30` no canto inferior esquerdo.
- Rótulos em português, como em `config/languages/Português/strings.conf`.

O que muda é só a **pele**: paleta navy/dourado, tipografia, cantos arredondados,
sombras, brilho no hover e um leve tratamento no fundo (`textures/bg_menu.png`).

## Como compilar e abrir

```bash
./build-edopro.sh
./run-mockup.sh
```

Ou apenas o alvo da prévia:

```bash
meson setup build -Dsound=miniaudio   # se ainda não existir
ninja -C build mockup/edopro-mockup
./run-mockup.sh
```

Também pode executar direto: `./build/mockup/edopro-mockup`. O fundo e a fonte
são localizados pelo caminho do executável, então funciona de qualquer diretório.

## Interação

- Passe o mouse pelos botões para ver o estado de hover.
- Clique nos itens para um aviso de prévia (as telas reais ainda não foram trocadas).
- **Sair** fecha a prévia, exatamente como no jogo.
- `ESC` também fecha.
- A janela é redimensionável; o menu mantém o tamanho e apenas se recentraliza,
  do mesmo jeito que o EDOPro faz em `Game::ResizeWin`.

## Observações

- Usa a fonte `fonts/NotoSansJP-Regular.otf` do repositório.
- Usa o mesmo Irrlicht e o mesmo `CGUITTFont` do jogo.
- Nenhuma textura externa além do fundo `textures/bg_menu.png`.
