#!/bin/bash
# build-edopro.sh - Compila o EDOPro (fork independente)
# Uso: ./build-edopro.sh
# Usa as dependências locais em deps/ocgcore, deps/irrlicht e deps/nlohmann_json.

set -e

cd "$(dirname -- "$0")"

# Meson/Ninja instalados via pip ficam em ~/.local/bin
export PATH="$HOME/.local/bin:$PATH"

echo "🔨 Iniciando build do EDOPro (Fork Independente)..."

if ! command -v meson >/dev/null 2>&1; then
    echo "❌ Meson não encontrado no PATH."
    echo "   Rode ./install-deps-edopro.sh ou instale com: pip install --user meson"
    exit 1
fi

if ! command -v ninja >/dev/null 2>&1; then
    echo "❌ Ninja não encontrado no PATH."
    echo "   Rode ./install-deps-edopro.sh"
    exit 1
fi

if [ ! -d "deps/ocgcore" ] || [ ! -d "deps/irrlicht" ]; then
    echo "❌ Pastas deps/ocgcore ou deps/irrlicht não encontradas."
    echo "   O código das dependências precisa estar integrado no repositório."
    exit 1
fi

# miniaudio é embutido no projeto (gframe/SoundBackends/miniaudio), não precisa de lib externa
MESON_FLAGS=(-Dsound=miniaudio)

if [ ! -f "build/build.ninja" ]; then
    echo "⚙️  Configurando build com Meson..."
    rm -rf build
    meson setup build "${MESON_FLAGS[@]}"
else
    echo "⚙️  Reconfigurando build existente..."
    meson setup --reconfigure build "${MESON_FLAGS[@]}"
fi

echo "🚀 Compilando..."
ninja -C build

echo "✅ Build concluído!"
echo "📍 Executável: build/gframe/EDOPro"
echo "▶️  Para rodar: ./run-edopro.sh"
echo "🖼️  Prévia visual: build/mockup/edopro-mockup"
echo "▶️  Para abrir a prévia: ./run-mockup.sh"
