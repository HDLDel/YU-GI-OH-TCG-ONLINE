#!/bin/bash
# build-edopro.sh - Compila o EDOPro após dependências instaladas
# Usage: ./build-edopro.sh

set -e

echo "🔨 Iniciando build do EDOPro..."

# 1. Inicializar submódulos se ainda não estiverem
if [ ! -d "deps/ocgcore" ] || [ ! -d "deps/irrlicht" ]; then
    echo "📦 Inicializando submódulos git..."
    git submodule update --init --recursive
fi

# 2. Verificar se build directory existe
if [ ! -d "build" ]; then
    echo "⚙️  Configurando build com Meson..."
    meson setup build -Denable-gui=true
fi

echo "🚀 Compilando..."
ninja -C build

echo "✅ Build concluído!"
echo "📍 Executável está em: build/edopro (ou build/edopro_client)"