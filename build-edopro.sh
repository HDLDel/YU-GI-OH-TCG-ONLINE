#!/bin/bash
# build-edopro.sh - Compila o EDOPro (fork independente)
# Usage: ./build-edopro.sh
# Este script substitui a necessidade de submódulos git,
# usando as dependências locais em deps/ocgcore e deps/irrlicht.

set -e

echo "🔨 Iniciando build do EDOPro (Fork Independente)..."

# 1. Verificar se diretórios de dependências existem
if [ ! -d "deps/ocgcore" ] || [ ! -d "deps/irrlicht" ]; then
    echo "⚠️  Aviso: Pastas deps/ocgcore/ ou deps/irrlicht/ não encontradas."
    echo "       As dependências podem precisar ser baixadas ou o build falhará."
    echo "       Rode './install-deps-edopro.sh' primeiro se precisar de ajuda."
fi

# 2. Configurar build com Meson (sem submódulos externos)
if [ ! -d "build" ]; then
    echo "⚙️  Configurando build com Meson (dependências locais)..."
    meson setup build -Denable-gui=true
fi

echo "🚀 Compilando..."
ninja -C build

echo "✅ Build concluído!"
echo "📍 Executável está em: build/edopro (ou conforme configurado no Meson)"