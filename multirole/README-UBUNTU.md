# Multirole no Ubuntu

Esta integração usa o Multirole como lobby/servidor central e mantém o EDOPro como cliente. O preparador local reúne os mesmos scripts, bancos, banlists e `libocgcore.so` usados por este projeto.

## Preparar no VPS

No diretório do projeto:

```bash
sudo apt update
sudo apt install -y build-essential meson ninja-build pkg-config \
  libboost-all-dev libgit2-dev libssl-dev libsqlite3-dev libfmt-dev git

./tools/setup_multirole_ubuntu.sh
```

O script cria `multirole/payload/` como repositórios Git locais e gera `multirole/config.json`. O banco `zz_cartas_caseiras.cdb` fica por último na ordem de merge, para que os textos e dados personalizados tenham prioridade quando houver o mesmo código.

## Compilar o Multirole

Baixe o código oficial do Multirole fora deste projeto e compile:

```bash
git clone https://github.com/DyXel/Multirole.git /opt/Multirole
meson setup /opt/Multirole/build /opt/Multirole
meson compile -C /opt/Multirole/build
```

Depois copie ou vincule o executável para `multirole/`:

```bash
install -m 755 /opt/Multirole/build/multirole ./multirole/multirole
```

## Executar

```bash
cd multirole
./multirole
```

O programa procura `config.json` no diretório atual, por isso o `cd multirole` é necessário.

Abra no firewall da VPS somente as portas do jogo:

```bash
sudo ufw allow 7922/tcp
sudo ufw allow 7911/tcp
```

Os clientes devem cadastrar o endereço da VPS no servidor/lobby usando a porta `7922`. A porta `7911` é usada para hospedar ou entrar nas salas. As portas de webhook do arquivo de configuração não precisam ser abertas à Internet; mantenha-as acessíveis apenas localmente.

## Atualizar os dados personalizados

Sempre que as cartas, scripts ou listas forem alterados, execute novamente:

```bash
./tools/setup_multirole_ubuntu.sh
```

O Multirole buscará os novos commits locais na próxima inicialização. Para uma atualização durante a execução, use os webhooks apenas localmente, trocando o token no `config.json` antes de expor qualquer endpoint.

O Multirole é um servidor separado do executável gráfico EDOPro; portanto, não é necessário iniciar o EDOPro na VPS. Os jogadores continuam usando o executável EDOPro deste projeto nos próprios computadores.
