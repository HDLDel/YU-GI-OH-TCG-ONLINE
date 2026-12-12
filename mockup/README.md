# Prévia visual do novo tema

Este diretório contém um **mockup nativo em Irrlicht** da interface proposta para
o EDOPro. Ele não é o jogo: serve para abrir, interagir e avaliar a linguagem
visual antes de aplicar as mudanças nas telas reais.

## O que aparece

- Janela principal com barra superior, status de servidor e versão.
- Painel de menu com botões em estados normal/hover.
- Prévia de um campo de duelo com slots, cartas viradas para baixo, barras de LP
  e indicador de fases.
- Modal de confirmação ao clicar em **Sair** (com botão de cancelar).
- Toasts de "Em breve" ao clicar nos outros modos.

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

## Observações

- Usa a fonte `fonts/NotoSansJP-Regular.otf` do repositório.
- Usa o mesmo Irrlicht e o mesmo `CGUITTFont` do jogo.
- Todo o desenho é feito com primitivas 2D, sem texturas externas.
- A janela é redimensionável; o layout se adapta.
