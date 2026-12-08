# Registro da sessão — Projeto EDOPro em português

Este arquivo registra as decisões, problemas, soluções e arquivos criados durante a sessão de trabalho no projeto.

## Projeto

- Projeto: fork do EDOPro.
- Sistema de desenvolvimento: Ubuntu/Linux.
- Diretório de trabalho:

```text
/home/del/Dev/YU-GI-OH TCG-ONLINE
```

- Distribuição funcional de referência:

```text
/home/del/Downloads/ProjectIgnis-EDOPro-41.0.2-linux/ProjectIgnis
```

- O executável precisa se chamar exatamente:

```text
EDOPro
```

## Objetivos definidos

1. Usar cartas personalizadas em português e em alta definição.
2. Usar os textos das cartas em português.
3. Mapear cartas da distribuição oficial para as cartas existentes em `expansions/pics` e em `YU-GI-OH COMPLETO`.
4. Melhorar a busca das cartas brasileiras dentro do editor de decks.
5. Criar uma lista de cartas clássicas brasileiras.
6. Aumentar a fonte da interface.
7. Corrigir problemas de áudio, imagens e carregamento de textos.
8. Criar decks prontos a partir dos decks extraídos.
9. Criar um deck em branco para personalização.
10. Permitir jogar contra a IA.
11. Preparar um servidor para jogar com amigos.
12. Usar Multirole em uma VPS Ubuntu.
13. Automatizar todo o deploy do servidor.

## Organização das cartas

Foi analisado que:

- A pasta `expansions` contém imagens em `pics`.
- A pasta `data/mapping` contém a relação de mapeamento das cartas.
- As coleções personalizadas incluem:

```text
cartascaseiras_yugioh_classicas_todas
cartascaseiras_yugioh_modernas_todas
```

- Essas coleções possuem aproximadamente 3 mil cartas.
- A base personalizada criada contém 2231 cartas mapeadas.
- As 2231 cartas mapeadas possuem imagens em `expansions/pics`.
- Foram encontrados 2236 arquivos PNG, incluindo imagens adicionais pendentes.

## Banco de cartas personalizado

Foi criado:

```text
expansions/cartas_caseiras.cdb
```

Para identificar as cartas brasileiras na pesquisa, foi reservado o setcode:

```text
0x7FFE
```

O nome do setcode foi configurado como:

```text
BR
```

Arquivos de configuração alterados:

```text
config/strings.conf
config/languages/Português/strings.conf
```

Também foi alterado o carregamento dos bancos em `gframe/data_handler.cpp`, fazendo o banco `cartas_caseiras.cdb` ser carregado depois dos bancos oficiais. Isso garante que os textos e dados personalizados tenham prioridade quando existe o mesmo código de carta.

## Pesquisa por BR

Foi alterado:

```text
gframe/deck_con.cpp
```

Quando a busca contém exatamente `BR`, o programa procura o setcode brasileiro `0x7FFE`.

O banco personalizado também é carregado depois dos bancos oficiais, evitando que os dados em inglês substituam os dados em português.

## Lista de cartas clássicas

Foi criada:

```text
lflists/BR_CLASSICAS.conf
```

Essa lista contém 1298 cartas clássicas identificadas na coleção personalizada.

## Fonte da interface

O tamanho da interface foi aumentado em 50% através da configuração:

```text
config/system.conf
```

Configuração aplicada:

```ini
dpi_scale = 1.500000
```

## Áudio

O projeto foi recompilado usando o backend `miniaudio`.

Configuração aplicada:

```ini
sound_backend = MINIAUDIO
```

O build confirmou o uso do backend de áudio `miniaudio`.

## Erros encontrados durante os testes

Foram registrados os seguintes erros:

```text
Failed to load strings!
Failed to create Irrlicht Engine device!
Couldn't load texture: cover
Exception occurred in repo https://github.com/ProjectIgnis/DeltaBagooska: indexer progress callback returned -1
```

Também foi identificado que o executável precisava ter o nome exato `EDOPro`. Quando recebeu outro nome, o programa não iniciava corretamente.

O executável funcional de referência estava em:

```text
/home/del/Downloads/ProjectIgnis-EDOPro-41.0.2-linux/ProjectIgnis
```

## Executáveis gerados

Executável principal do build:

```text
build/gframe/EDOPro
```

Executável na raiz do projeto:

```text
EDOPro
```

Também foram preservadas cópias de segurança:

```text
EDOPro.nosound
EDOPro.old
```

Foi criado um lançador:

```text
run-edopro.sh
```

Ele executa o binário com o diretório do projeto como diretório de dados.

## Decks prontos

Foi criado o script:

```text
tools/import_extracted_decks.py
```

Ele importa os decks encontrados em:

```text
/home/del/Dev/YU-GI-OH TCG-ONLINE/YU-GI-OH COMPLETO/cartascaseiras_yugioh_decks-extracted
```

A pasta abaixo foi ignorada por ser uma coleção diferente:

```text
Yu-Gi-Oh-HD
```

Foram gerados 60 decks com nomes no formato:

```text
BR - Nome do Deck.ydk
```

Algumas cartas não possuíam código no banco e foram registradas como pendentes:

- Armadilha do Alçapão
- Parede de Fogo
- Martelo Mágico
- Lança-Bolhas
- Garra Maligna

Também foi criado um deck vazio:

```text
deck/BR - Deck Personalizado.ydk
```

Conteúdo:

```text
#created by YU-GI-OH TCG-ONLINE
#main
#extra
!side
```

## Jogar contra a IA

Foi identificado que o projeto contém a estrutura do WindBot e decks de IA em:

```text
WindBot/Decks
```

Também foi esclarecido que os desafios são uma opção diferente dos decks prontos da IA.

## Servidor local e Multirole

Inicialmente foi considerado usar o servidor integrado do EDOPro para partidas locais. Depois foi decidido usar o Multirole para hospedar na VPS.

O Multirole é um servidor separado que fornece:

- Lobby centralizado.
- Lista de salas.
- Entrada de jogadores nas salas.
- Processamento de duelos através do `libocgcore`.
- Carregamento de scripts, bancos, banlists e core por repositórios Git.

Portas escolhidas:

| Porta | Função |
|---:|---|
| `7922/TCP` | Lobby/lista de salas |
| `7911/TCP` | Entrada e hospedagem das salas |

As portas de webhook não devem ser expostas à Internet.

## Integração local do Multirole

Foi criado o preparador:

```text
tools/setup_multirole_ubuntu.sh
```

Ele cria repositórios Git locais em:

```text
multirole/payload/scripts
multirole/payload/databases
multirole/payload/banlists
multirole/payload/bin
```

O banco personalizado é renomeado para:

```text
zz_cartas_caseiras.cdb
```

O prefixo `zz_` garante que ele seja mesclado depois dos bancos oficiais e tenha prioridade.

Foram criados:

```text
multirole/config.json.template
multirole/config.json
multirole/README-UBUNTU.md
```

O arquivo de configuração usa:

```text
lobbyListingPort = 7922
roomHostingPort = 7911
coreType = hornet
loadPerRoom = true
```

O modo `hornet` isola os duelos e melhora a estabilidade em caso de falha do core.

## Guia manual de deploy

Foi criado:

```text
DEPLOY_MULTIROLE_UBUNTU.md
```

Esse guia explica:

- Instalação das dependências do Ubuntu.
- Cópia do projeto para `/opt/edopro`.
- Preparação dos dados.
- Download e compilação do Multirole.
- Configuração do firewall.
- Criação do serviço `systemd`.
- Inicialização e reinicialização do servidor.
- Logs e diagnóstico.

## Deploy automático

Foi criado o instalador completo:

```text
deploy_multirole_ubuntu.sh
```

Uso na VPS:

```bash
cd /opt/edopro
chmod +x deploy_multirole_ubuntu.sh
./deploy_multirole_ubuntu.sh
```

O script executa automaticamente:

1. Instala as dependências usando `apt`.
2. Instala o UFW.
3. Prepara os scripts, bancos, banlists e core personalizados.
4. Baixa o código do Multirole.
5. Compila o servidor com Meson/Ninja.
6. Instala o executável em `multirole/multirole`.
7. Libera as portas `7922` e `7911`.
8. Cria `/etc/systemd/system/edopro-multirole.service`.
9. Ativa o serviço na inicialização do Ubuntu.
10. Inicia ou reinicia o servidor.
11. Exibe o estado final do serviço.

Comandos úteis depois do deploy:

```bash
sudo systemctl status edopro-multirole
sudo systemctl restart edopro-multirole
sudo systemctl stop edopro-multirole
sudo journalctl -u edopro-multirole -f
```

## O que precisa ser feito manualmente

A única etapa externa ao script é copiar todos os arquivos do projeto para a VPS. Depois disso, basta executar:

```bash
./deploy_multirole_ubuntu.sh
```

Os jogadores devem cadastrar o IP ou domínio da VPS no EDOPro usando a porta `7922`.

## Situação atual

- O executável EDOPro foi compilado.
- O nome correto do executável é `EDOPro`.
- As cartas personalizadas estão mapeadas.
- O banco brasileiro foi criado.
- A pesquisa por `BR` foi implementada.
- A lista `BR_CLASSICAS.conf` foi criada.
- Os decks personalizados foram importados.
- O deck vazio foi criado.
- A preparação do Multirole foi implementada.
- O guia de deploy manual foi criado.
- O instalador automático para Ubuntu foi criado.
- O instalador automático passou pela validação de sintaxe Bash.
