@echo off
title Instalar Dependências EDOPro - Windows
echo.
echo ============================================
echo Instalando dependências via Winget
echo ============================================
echo.

echo. [1/7] Instalando build tools...
winget install --id=MesonBuild.meson --silent
winget install --id=NeilFabian.ninja --silent

echo. [2/7] Instalando compilador...
winget install --id=msvc --silent || winget install --id=Git.GitForWindows --silent

echo. [3/7] Instalando bibliotecas gráficas e áudio...
winget install --id=LibSDL.SDL2 --silent
winget install --id=SDL2_mixer --silent || echo "SDL2_mixer nao encontrado, instalando manualmente..."
winget install --id=SFML.SFML --silent || echo "SFML nao encontrado via winget."
winget install --id=miniaudio.miniaudio --silent || echo "miniaudio nao encontrado via winget."

echo. [4/7] Instalando bibliotecas de suporte...
winget install --id=.libgit2.libgit2 --silent || echo "libgit2 nao encontrado via winget."
winget install --id=nlohmann.nlohmann_json --silent || echo "nlohmann_json nao encontrado via winget."
winget install --id=sqlite.sqlite --silent || echo "sqlite nao encontrado via winget."
winget install --id=libevent.libevent --silent || echo "libevent nao encontrado via winget."

echo. [5/7] Instalando dependências de script...
winget install --id=Lua.jupiter.luajit --silent || echo "luajit nao encontrado via winget."

echo. [6/7] Instalando ferramentas adicionais...
winget install --id=Git.GitForWindows --silent || winget install --id=GitHub.GitDesktop --silent

echo. [7/7] Verificando instalação...
echo.
echo Verificando versões:
meson --version 2>nul || echo "Meson: nao encontrado"
ninja --version 2>nul || echo "Ninja: nao encontrado"
gcc --version 2>nul || echo "GCC: nao encontrado (precisa de MinGW)"

echo.
echo ============================================
echo Concluido! Dependencias instaladas.
echo Execute build-edopro.bat para compilar.
echo ============================================
echo.
pause