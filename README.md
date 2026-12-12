# YU-GI-OH TCG-ONLINE (EDOPro)

## Aviso Importante sobre Compatibilidade

**Este fork (EDOPro) pode ser incompatível com projetos anteriores e outros simuladores YGOPro.** Devido às muitas mudanças acumuladas neste cliente e em seu core (ocgcore), ele é incompatível com simuladores não derivados desta fork. Este repositório destina-se exclusivamente ao uso entre amigos e grupos de jogo, não sendo recomendado para uso geral ou projetos que exigem compatibilidade com versões oficiais ou outros simuladores.

## Sobre este Projeto

**YU-GI-OH TCG-ONLINE** (conhecido como EDOPro) é um simulador de duelos automático, uma versão avançada e "de sangria" (bleeding-edge) do clássico YGOPro. Este projeto é mantido por uma colaboração internacional de voluntários e fãs de Yu-Gi-Oh!

## ⚠️ Uso Restrito a Amigos e Grupos

**Este projeto foi desenvolvido para uso exclusivo entre amigos e grupos de jogo.** Não recomendamos o uso deste fork para:
- Servidores públicos de duelo
- Competições oficiais ou torneios
- Divulgação em grandes comunidades
- Qualquer uso que exija compatibilidade com versões oficiais do YGOPro

As mecânicas, cartas e regras foram modificadas para grupos de amigos, podendo não seguir as regras oficiais mais recentes do Yu-Gi-Oh! da Konami.

## História e Origem

Este projeto é um fork do YGOPro client, powered por nosso próprio fork do ocgcore. Devido às muitas mudanças acumuladas ao longo do tempo, tornou-se incompatível com simuladores não derivados desta fork.

## Projetos Relacionados

- [WindBot Ignite](https://github.com/ProjectIgnis/windbot/) - Ferramentas complementares
- Outros projetos da comunidade Ignis podem ser encontrados no GitHub organization

## Compilação

### Linux

```bash
./install-deps-edopro.sh   # apenas na primeira vez
./build-edopro.sh
./run-edopro.sh
```

### Windows

```bat
install-deps.bat
build.bat
build\gframe\EDOPro.exe
```

Os scripts usam **Meson/Ninja** e as dependências integradas em `deps/` (ocgcore, Irrlicht e nlohmann_json).

## Prévia visual do novo tema

Antes de aplicar o novo visual nas telas do jogo, existe um **mockup nativo em Irrlicht** para avaliar a direção visual:

```bash
./build-edopro.sh
./run-mockup.sh
```

O mockup reproduz o **mesmo menu principal** do EDOPro, com as mesmas posições do jogo real (`1024x640`, janela do menu em `510 ± largura/2`, `y = 200..450`, botões `260x30`). Só a pele muda: cores, tipografia, cantos, sombras e estados de hover. O código fica em `mockup/` e usa a mesma fonte e o mesmo `CGUITTFont` do projeto.

## Como Contribuir

Como este é um projeto focado em uso entre amigos, contributions são bem-vindas principalmente para:
- Novas cartas e scripts para uso pessoal/grupal
- Melhorias de interface para grupos de amigos
- Bug fixes que não quebrem a compatibilidade do grupo

Para suggestions ou feature requests, entre em contato pela nossa comunidade discords ou canais oficiais.

## Licença

EDOPro é software livre e de código aberto licenciado sob a GNU Affero General Public License, versão 3 ou mais recente (AGPL-3.0-or-later).

Dependências e recursos podem ser fornecidos sob diferentes licenças. Por favor, consulte [LICENSE](LICENSE) e [COPYING](COPYING) para mais detalhes.

## Marca Registrada

Yu-Gi-Oh! é uma marca registrada de Shueisha e Konami. Este projeto não está afiliado ou endossado por Shueisha ou Konami.

---

**Divirta-se dulando com seus amigos!** 🃏🎮