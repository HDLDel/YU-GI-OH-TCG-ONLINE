@echo off
title Compilar EDOPro - Windows
echo.
echo ============================================
echo Compilando EDOPro (Fork Independente)
echo ============================================
echo.

if not exist build (
    echo. [1/3] Criando pasta de build...
    mkdir build
)

echo. [2/3] Executando Meson setup...
meson setup build -Denable-gui=true --warnings=none

echo. [3/3] Iniciando compilacao com Ninja...
ninja -C build

echo.
echo ============================================
echo Build concluido!
echo.
echo Executavel gerado em: build/edopro.exe (ou conforme configuracao do Meson)
echo.
echo Para rodar:
echo   build\edopro.exe
echo.
pause