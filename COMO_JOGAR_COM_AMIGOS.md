# Como criar uma sala para jogar com amigos no EDOPro

Este manual explica como usar esta versão do projeto para jogar partidas entre dois ou mais computadores.

## 1. Abra a versão correta

No computador que será o servidor, abra o projeto pela raiz:

```bash
cd "/home/del/Dev/YU-GI-OH TCG-ONLINE"
./EDOPro
```

Os jogadores devem usar a mesma versão do EDOPro e, de preferência, os mesmos arquivos de cartas, imagens, scripts e listas.

## 2. Criar uma sala na rede local

No computador do anfitrião:

1. No menu principal, clique em **Sala local**.
2. Configure o nome da sala, senha e regras.
3. Confirme a criação da sala.
4. Escolha seu deck e marque-se como pronto.

A porta padrão desta versão é:

```text
7911
```

Para descobrir o endereço IP local do anfitrião, use:

```bash
ip -4 addr
```

Procure o endereço da rede, normalmente algo como `192.168.1.25` ou `10.0.0.15`.

No computador do amigo:

1. Clique em **Sala local**.
2. Escolha a opção de entrar em uma sala.
3. Informe o IP do anfitrião.
4. Informe a porta `7911`.
5. Digite a senha, se houver.
6. Entre na sala e selecione um deck.

Exemplo:

```text
Endereço: 192.168.1.25
Porta:    7911
```

Todos os computadores precisam estar na mesma rede local para esse método funcionar.

## 3. Liberar a porta no firewall do Linux

Se o amigo não conseguir entrar, libere a porta no computador anfitrião:

```bash
sudo ufw allow 7911/tcp
```

Se o sistema não usa `ufw`, permita a porta TCP `7911` no firewall correspondente.

## 4. Hospedar em uma VPS

Também é possível usar uma VPS Linux como anfitrião. A VPS não precisa de monitor físico, mas o EDOPro integrado precisa de uma tela virtual.

Na VPS, instale os componentes básicos:

```bash
sudo apt update
sudo apt install xvfb tmux
```

Envie o diretório completo do projeto para a VPS e entre nele:

```bash
cd "/caminho/para/YU-GI-OH TCG-ONLINE"
```

Libere a porta do servidor:

```bash
sudo ufw allow 7911/tcp
```

Inicie o EDOPro dentro de uma sessão persistente:

```bash
tmux new -s edopro
xvfb-run -a ./EDOPro
```

Pressione `Ctrl+B`, depois `D`, para deixar o processo rodando em segundo plano. Para voltar à sessão:

```bash
tmux attach -t edopro
```

Os amigos entram usando o IP público da VPS e a porta `7911`:

```text
Endereço: IP_PÚBLICO_DA_VPS
Porta:    7911
```

Na VPS não é necessário configurar redirecionamento de porta no roteador. É necessário liberar a porta tanto no firewall da VPS quanto no firewall do provedor, caso exista um painel de regras de rede.

O projeto atual usa o servidor integrado ao cliente. Portanto, a janela do EDOPro precisa permanecer aberta dentro do `tmux`; fechar o processo encerra a sala.

## 5. Jogar pela internet a partir de um computador doméstico

Para amigos que estão fora da sua rede:

1. Descubra o IP público do anfitrião.
2. No roteador, crie um redirecionamento da porta TCP `7911` para o IP local do computador anfitrião.
3. Libere também a porta no firewall do Linux.
4. O amigo informa o IP público e a porta `7911` no EDOPro.

O IP local do computador anfitrião deve ser fixado no roteador ou configurado como reserva DHCP; caso contrário, o redirecionamento pode parar de funcionar depois que o computador reiniciar.

## 6. Usar suas cartas e decks brasileiros

Para usar a lista de cartas clássicas brasileiras:

1. No construtor de decks, escolha a lista `BR CLASSICAS`.
2. Monte ou selecione um deck da pasta `deck/`.
3. Para localizar as cartas personalizadas, pesquise por `BR`.

Os amigos precisam ter a mesma expansão instalada, incluindo:

```text
expansions/cartas_caseiras.cdb
expansions/pics/
expansions/script/
```

## 7. Adicionar a IA na sala

Depois de criar a sala:

1. Na tela de preparação do duelo, clique em **WindBot**.
2. Selecione um deck da IA ou um deck personalizado da pasta `deck/`.
3. Clique em **Adicionar WindBot**.

## Problemas comuns

### O amigo não encontra a sala

Confira:

- se o IP está correto;
- se ambos estão na mesma rede, no caso de uma sala local;
- se a porta usada é `7911`;
- se o firewall liberou a porta TCP `7911`;
- se o roteador está redirecionando a porta para o computador correto;
- se o anfitrião abriu `./EDOPro` na pasta do projeto.

### O jogo mostra cartas diferentes ou cartas padrão

Confirme que todos estão usando os mesmos arquivos em `expansions/`, principalmente `cartas_caseiras.cdb`, `pics/` e `script/`.

### A sala fecha ao iniciar o duelo

Verifique se todos os jogadores têm os scripts das cartas e a mesma versão do banco de cartas. Um deck com cartas anime-only sem código completo pode não funcionar corretamente.
