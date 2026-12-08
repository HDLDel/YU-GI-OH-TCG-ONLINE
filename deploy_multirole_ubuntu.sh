#!/usr/bin/env bash
set -Eeuo pipefail

# Deploy completo do Multirole para este projeto EDOPro.
# Execute este arquivo na VPS, a partir da raiz do projeto.

project_dir="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
multirole_source="/opt/Multirole"
service_name="edopro-multirole"

if [ "$(id -u)" -eq 0 ]; then
    run_user="${SUDO_USER:-root}"
else
    run_user="$(id -un)"
fi

if [ "$run_user" = "root" ]; then
    echo "Execute este script com um usuário normal que tenha sudo." >&2
    exit 1
fi

if ! command -v sudo >/dev/null 2>&1; then
    echo "sudo não está instalado. Instale-o ou execute em uma VPS Ubuntu com usuário administrativo." >&2
    exit 1
fi

echo "==> Validando acesso administrativo..."
sudo -v

echo "==> Instalando dependências do Ubuntu..."
sudo env DEBIAN_FRONTEND=noninteractive apt-get update
sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y \
    build-essential \
    git \
    meson \
    ninja-build \
    pkg-config \
    libboost-all-dev \
    libgit2-dev \
    libssl-dev \
    libsqlite3-dev \
    libfmt-dev \
    ufw

for required_file in \
    "$project_dir/tools/setup_multirole_ubuntu.sh" \
    "$project_dir/expansions/cartas_caseiras.cdb" \
    "$project_dir/libocgcore.so"; do
    if [ ! -e "$required_file" ]; then
        echo "Arquivo obrigatório não encontrado: $required_file" >&2
        exit 1
    fi
done

echo "==> Preparando os dados personalizados do projeto..."
chmod +x "$project_dir/tools/setup_multirole_ubuntu.sh"
"$project_dir/tools/setup_multirole_ubuntu.sh"

echo "==> Baixando o código do Multirole..."
if [ -d "$multirole_source/.git" ]; then
    git -C "$multirole_source" fetch --depth 1 origin
    git -C "$multirole_source" reset --hard FETCH_HEAD
else
    sudo mkdir -p "$(dirname "$multirole_source")"
    if [ -e "$multirole_source" ]; then
        sudo mv "$multirole_source" "${multirole_source}.backup.$(date +%Y%m%d%H%M%S)"
    fi
    sudo git clone --depth 1 https://github.com/DyXel/Multirole.git "$multirole_source"
    sudo chown -R "$run_user":"$run_user" "$multirole_source"
fi

echo "==> Compilando o Multirole..."
if [ -d "$multirole_source/build" ]; then
    meson setup "$multirole_source/build" "$multirole_source" --wipe
else
    meson setup "$multirole_source/build" "$multirole_source"
fi
meson compile -C "$multirole_source/build"

echo "==> Instalando o executável do servidor..."
install -m 755 "$multirole_source/build/multirole" "$project_dir/multirole/multirole"

echo "==> Configurando o firewall..."
sudo ufw allow 22/tcp
sudo ufw allow 7922/tcp
sudo ufw allow 7911/tcp
sudo ufw --force enable

echo "==> Criando o serviço systemd..."
service_file="$(mktemp)"
trap 'rm -f "$service_file"' EXIT
cat > "$service_file" <<EOF
[Unit]
Description=EDOPro Multirole Server
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=$run_user
WorkingDirectory=$project_dir/multirole
ExecStart=$project_dir/multirole/multirole
Restart=on-failure
RestartSec=5
LimitNOFILE=65535

[Install]
WantedBy=multi-user.target
EOF

sudo install -m 644 "$service_file" "/etc/systemd/system/$service_name.service"
sudo systemctl daemon-reload
sudo systemctl enable "$service_name"
sudo systemctl restart "$service_name"

echo
echo "============================================================"
echo "Deploy concluído."
echo "============================================================"
echo "Servidor: $project_dir/multirole/multirole"
echo "Lobby:    porta 7922/TCP"
echo "Salas:    porta 7911/TCP"
echo "Serviço:  $service_name"
echo
echo "Verificando o serviço..."
sudo systemctl --no-pager --full status "$service_name" || true
echo
echo "Para acompanhar os logs:"
echo "  sudo journalctl -u $service_name -f"
echo
echo "Os jogadores devem adicionar o IP desta VPS usando a porta 7922."
