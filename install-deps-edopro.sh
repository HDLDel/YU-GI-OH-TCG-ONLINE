#!/bin/bash
# install-deps-edopro.sh - Instala as dependências para compilar o EDOPro
# Suporta Arch Linux e Ubuntu/Debian
# Uso: ./install-deps-edopro.sh

set -e

cd "$(dirname -- "$0")"

if [ "$(id -u)" -eq 0 ]; then
    SUDO=""
else
    SUDO="sudo"
fi

if [ -f /etc/arch-release ]; then
    DISTRO="ARCH"
elif [ -f /etc/os-release ]; then
    . /etc/os-release
    if [[ "$ID" == "ubuntu" || "$ID" == "debian" ]]; then
        DISTRO="UBUNTU"
    else
        DISTRO="UNKNOWN"
    fi
else
    DISTRO="UNKNOWN"
fi

echo "📦 Distribuição detectada: $DISTRO"

case "$DISTRO" in
    ARCH)
        echo "🔧 Instalando dependências via pacman..."
        $SUDO pacman -S --needed --noconfirm \
            base-devel meson ninja gcc pkgconf git \
            freetype2 libgit2 fmt libevent nlohmann-json \
            curl sqlite \
            sdl2 \
            libx11 libxrandr libxext libxcursor libxi wayland \
            zlib bzip2 libpng libjpeg-turbo alsa-lib
        ;;

    UBUNTU)
        echo "🔧 Instalando dependências via apt..."
        $SUDO apt update
        $SUDO apt install -y --no-install-recommends \
            build-essential pkg-config meson ninja-build git \
            libfreetype6-dev \
            libgit2-dev \
            libfmt-dev \
            libevent-dev \
            libnlohmann-json3-dev \
            libcurl4-openssl-dev \
            libsqlite3-dev \
            libsdl2-dev \
            libx11-dev libxrandr-dev libxext-dev libxcursor-dev libxi-dev libwayland-dev \
            libgl1-mesa-dev \
            zlib1g-dev libbz2-dev libpng-dev libjpeg-dev libasound2-dev

        # O Meson dos repositórios do Ubuntu 22.04 é antigo demais (precisa >= 1.3)
        if ! meson --version >/dev/null 2>&1 || \
           [ "$(meson --version | cut -d. -f1)" -lt 1 ] || \
           { [ "$(meson --version | cut -d. -f1)" -eq 1 ] && [ "$(meson --version | cut -d. -f2)" -lt 3 ]; }; then
            echo "🔧 Instalando Meson >= 1.3 via pip..."
            $SUDO apt install -y python3-pip
            if ! python3 -m pip install --user --break-system-packages "meson>=1.3"; then
                python3 -m pip install --user "meson>=1.3"
            fi
            export PATH="$HOME/.local/bin:$PATH"
        fi
        ;;

    *)
        echo "⚠️  Distribuição não suportada automaticamente."
        echo "Instale manualmente:"
        echo "  - meson (>= 1.3), ninja, gcc/g++, pkg-config"
        echo "  - freetype2, libgit2, fmt, libevent, nlohmann-json"
        echo "  - curl, sqlite3"
        echo "  - SDL2"
        echo "  - headers de X11/Wayland e OpenGL"
        exit 1
        ;;
esac

echo "✅ Dependências instaladas!"
echo "▶️  Agora rode: ./build-edopro.sh"
