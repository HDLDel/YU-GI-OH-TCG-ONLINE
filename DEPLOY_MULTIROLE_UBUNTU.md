# Deploy do servidor Multirole no Ubuntu

Este guia explica como colocar o servidor Multirole do seu EDOPro em uma VPS Ubuntu.

O servidor ficará na VPS. Os seus amigos continuarão usando o executável `EDOPro` nos próprios computadores.

## 1. Requisitos

Você precisa de::

- Uma VPS com Ubuntu 22.04 ou mais recente.
- Acesso SSH como usuário com `sudo`.
- Um endereço IP público ou domínio apontando para a VPS.
- O projeto deste EDOPro copiado para a VPS.

Neste exemplo, o projeto ficará em:

```text
/opt/edopro
```

## Instalação automática

Depois de copiar o projeto para a VPS, você pode executar tudo de uma vez:

```bash
cd /opt/edopro
chmod +x deploy_multirole_ubuntu.sh
./deploy_multirole_ubuntu.sh
```

O script instala as dependências, baixa e compila o Multirole, prepara as cartas brasileiras, configura as portas, cria o serviço do sistema e inicia o servidor.

Depois disso, basta conferir o status:

```bash
sudo systemctl status edopro-multirole
```

As etapas abaixo explicam o que o script faz e também podem ser usadas para instalação manual.

## 2. Acessar a VPS

No seu computador, conecte-se usando SSH:

```bash
ssh usuario@IP_DA_VPS
```

Substitua `usuario` e `IP_DA_VPS` pelos dados da sua VPS.

## 3. Instalar as dependências

Na VPS, execute:

```bash
sudo apt update
sudo apt install -y \
  build-essential \
  git \
  meson \
  ninja-build \
  pkg-config \
  libboost-all-dev \
  libgit2-dev \
  libssl-dev \
  libsqlite3-dev \
  libfmt-dev
```

## 4. Copiar o projeto para a VPS

Uma forma simples é criar a pasta e copiar o projeto usando `scp` a partir do seu computador.

No seu computador, dentro da pasta que contém o projeto:

```bash
scp -r . usuario@IP_DA_VPS:/tmp/edopro-upload
```

Depois, na VPS:

```bash
sudo mkdir -p /opt/edopro
sudo cp -a /tmp/edopro-upload/. /opt/edopro/
sudo chown -R "$USER":"$USER" /opt/edopro
cd /opt/edopro
```

Se o projeto já estiver na VPS, apenas entre na pasta correta:

```bash
cd /opt/edopro
```

## 5. Preparar os dados do Multirole

Execute o preparador incluído no projeto:

```bash
chmod +x tools/setup_multirole_ubuntu.sh
./tools/setup_multirole_ubuntu.sh
```

Esse comando cria automaticamente:

- Scripts oficiais e personalizados.
- Bancos de cartas oficiais.
- O banco `zz_cartas_caseiras.cdb` com as cartas brasileiras.
- As banlists do projeto.
- O `libocgcore.so` usado pelo EDOPro.
- O arquivo `multirole/config.json`.

## 6. Baixar e compilar o Multirole

Baixe o código do Multirole em uma pasta separada:

```bash
sudo git clone https://github.com/DyXel/Multirole.git /opt/Multirole
sudo chown -R "$USER":"$USER" /opt/Multirole
```

Compile:

```bash
meson setup /opt/Multirole/build /opt/Multirole
meson compile -C /opt/Multirole/build
```

Copie o executável compilado para o projeto:

```bash
install -m 755 /opt/Multirole/build/multirole /opt/edopro/multirole/multirole
```

## 7. Testar manualmente

Antes de criar o serviço automático, teste o servidor no terminal:

```bash
cd /opt/edopro/multirole
./multirole
```

Se funcionar, aparecerão mensagens de inicialização e carregamento dos repositórios.

Para parar o servidor durante o teste, pressione:

```text
Ctrl+C
```

Se aparecer erro de dependência ou biblioteca, copie a mensagem completa para diagnosticar antes de continuar.

## 8. Liberar as portas no firewall

Se o UFW estiver ativo, libere as duas portas usadas pelos jogadores:

```bash
sudo ufw allow OpenSSH
sudo ufw allow 7922/tcp
sudo ufw allow 7911/tcp
sudo ufw enable
sudo ufw status
```

As portas funcionam assim:

| Porta | Função |
|---:|---|
| `7922/TCP` | Lista de salas/lobby |
| `7911/TCP` | Entrada e hospedagem das salas |

Não abra as portas `34343`, `62672`, `49382` e `43632` para a Internet. Elas são usadas pelos webhooks internos do Multirole.

Também confira o firewall da própria empresa da VPS, caso exista um painel externo de regras de rede.

## 9. Criar um serviço automático

Crie o arquivo do serviço:

```bash
sudo nano /etc/systemd/system/edopro-multirole.service
```

Cole este conteúdo:

```ini
[Unit]
Description=EDOPro Multirole Server
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=USUARIO_DA_VPS
WorkingDirectory=/opt/edopro/multirole
ExecStart=/opt/edopro/multirole/multirole
Restart=on-failure
RestartSec=5
LimitNOFILE=65535

[Install]
WantedBy=multi-user.target
```

Troque `USUARIO_DA_VPS` pelo seu usuário Linux. Por exemplo, se o usuário for `ubuntu`, use:

```ini
User=ubuntu
```

Ative e inicie o serviço:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now edopro-multirole
```

Verifique o estado:

```bash
sudo systemctl status edopro-multirole
```

Para acompanhar os logs:

```bash
journalctl -u edopro-multirole -f
```

## 10. Configurar o EDOPro dos jogadores

Em cada computador:

1. Abra o EDOPro.
2. Entre na tela de servidores/lobby.
3. Adicione o IP ou domínio da VPS.
4. Use a porta `7922` para o lobby.
5. Entre em uma sala existente ou crie uma nova sala.

Se o cliente pedir a porta da sala, use `7911`.

Todos os jogadores devem usar uma versão compatível do seu EDOPro, com os mesmos scripts, banco de cartas e `libocgcore`.

## 11. Atualizar cartas, textos ou banlists

Depois de alterar cartas ou scripts no projeto, execute na VPS:

```bash
cd /opt/edopro
./tools/setup_multirole_ubuntu.sh
sudo systemctl restart edopro-multirole
```

Isso atualiza os repositórios locais usados pelo Multirole e reinicia o servidor com os dados novos.

## 12. Comandos de manutenção

Ver o estado:

```bash
sudo systemctl status edopro-multirole
```

Reiniciar:

```bash
sudo systemctl restart edopro-multirole
```

Parar:

```bash
sudo systemctl stop edopro-multirole
```

Ver as últimas mensagens:

```bash
journalctl -u edopro-multirole -n 100 --no-pager
```

Verificar se as portas estão abertas localmente:

```bash
sudo ss -ltnp | grep -E ':7922|:7911'
```

## 13. Problemas comuns

### O serviço não inicia

Veja o erro real:

```bash
journalctl -u edopro-multirole -n 100 --no-pager
```

Confirme também se estes arquivos existem:

```bash
ls -l /opt/edopro/multirole/multirole
ls -l /opt/edopro/multirole/config.json
ls -l /opt/edopro/libocgcore.so
```

### O lobby não aparece

Confira:

```bash
sudo ufw status
sudo ss -ltnp | grep 7922
```

Verifique se a porta `7922/TCP` também foi liberada no painel da VPS.

### A sala não conecta

Confira a porta `7911/TCP` no firewall e confirme que ela está liberada no painel externo da VPS.

### Cartas aparecem como desconhecidas

Execute novamente:

```bash
cd /opt/edopro
./tools/setup_multirole_ubuntu.sh
sudo systemctl restart edopro-multirole
```

Depois confirme que todos os jogadores estão usando os arquivos atualizados do projeto.

### Não é possível compilar o Multirole

Confirme se as dependências foram instaladas e tente novamente:

```bash
meson setup /opt/Multirole/build /opt/Multirole --wipe
meson compile -C /opt/Multirole/build
```
