@echo off
setlocal
title Compilar EDOPro - Windows (MSYS2/MinGW64)

set "ROOT=%~dp0"

echo ============================================
echo Compilando EDOPro (Fork Independente)
echo ============================================
echo.

if not exist "C:\msys64\usr\bin\bash.exe" (
    echo MSYS2 nao encontrado em C:\msys64
    echo Rode install-deps.bat primeiro.
    echo.
    pause
    exit /b 1
)

set "MSYSTEM=MINGW64"

echo Compilando dentro do MSYS2/MinGW64...
"C:\msys64\usr\bin\bash.exe" -lc "cd \"$(cygpath -u '%ROOT%')\" && ./build-edopro.sh"

if errorlevel 1 (
    echo.
    echo ============================================
    echo Build falhou. Veja os erros acima.
    echo ============================================
    pause
    exit /b 1
)

echo.
echo ============================================
echo Build concluido!
echo Executavel: build\gframe\EDOPro.exe
echo Previa visual: build\mockup\edopro-mockup.exe
echo ============================================
pause
