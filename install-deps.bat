@echo off
setlocal
title Instalar Dependencias EDOPro - Windows (MSYS2/MinGW64)

echo ============================================
echo Instalando dependencias via MSYS2/MinGW64
echo ============================================
echo.

echo [1/3] Instalando MSYS2 via winget...
winget install --id MSYS2.MSYS2 -e --silent --accept-package-agreements --accept-source-agreements

if not exist "C:\msys64\usr\bin\bash.exe" (
    echo.
    echo MSYS2 nao foi encontrado em C:\msys64
    echo Instale manualmente em https://www.msys2.org/ e rode este script de novo.
    echo.
    pause
    exit /b 1
)

set "MSYSTEM=MINGW64"

echo.
echo [2/3] Atualizando o MSYS2...
"C:\msys64\usr\bin\bash.exe" -lc "pacman -Syu --noconfirm"

echo.
echo [3/3] Instalando compilador e bibliotecas...
"C:\msys64\usr\bin\bash.exe" -lc "pacman -S --noconfirm --needed mingw-w64-x86_64-gcc mingw-w64-x86_64-pkgconf meson ninja mingw-w64-x86_64-freetype mingw-w64-x86_64-libgit2 mingw-w64-x86_64-fmt mingw-w64-x86_64-libevent mingw-w64-x86_64-nlohmann-json mingw-w64-x86_64-curl mingw-w64-x86_64-sqlite3 mingw-w64-x86_64-SDL2 mingw-w64-x86_64-zlib mingw-w64-x86_64-bzip2 mingw-w64-x86_64-libpng mingw-w64-x86_64-libjpeg-turbo git"

echo.
echo ============================================
echo Dependencias instaladas!
echo Agora execute build.bat
echo ============================================
pause
