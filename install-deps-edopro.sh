#!/bin/bash
# install-deps-edopro.sh - Instala dependências para compilar EDOPro
# Suporta Arch Linux e Ubuntu/Debian
# Usage: ./install-deps-edopro.sh

set -e

# Detectar distro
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

echo "📦 Detectado: $DISTRO"

# Instalar dependências baseado na distro
case "$DISTRO" in
    ARCH)
        echo "� Arch Linux - Instalando dependências via pacman..."
        pacman -S --needed --noconfirm \
            meson ninja gcc gcc-libs \
            python3-pkgconfig \
            freetype2 libgit2 fmt nlohmann-json \
            libcurl openssl sqlite \
            sdl2_mixer sfml miniaudio \
            luajit readline \
            libevent curl
        ;;
        
    UBUNTU)
        echo "� Ubuntu/Debian - Instalando dependências via apt..."
        sudo apt update
        sudo apt install -y --no-install-recommends \
            meson ninja-build gcc \
            pkg-config \
            libfreetype6-dev \
            libgit2-dev \
            libfmt-dev \
            libnlohmann-json3-dev \
            libcurl4-openssl-dev \
            libsqlite3-dev \
            libsdl2-mixer-dev \
            libsfml-dev \
            libminiaudio-dev \
            luajit \
            libreadline-dev \
            libevent-dev \
            curl
        ;;
        
    *)
        echo "⚠️ Distribuição não suportada automaticamente: $DISTRO"
        echo "Por favor, instale manualmente:"
        echo "  - meson, ninja, gcc"
        echo " - freetype2, libgit2, fmt, nlohmann-json"
        echo " - libsdl2-mixer, sfml, miniaudio"
        echo " - libcurl, sqlite3, libevent, readline"
        exit 1
        ;;
esac

echo "✅ Dependências instaladas!"
echo "🔄 Agora rode: ./build-edopro.sh"