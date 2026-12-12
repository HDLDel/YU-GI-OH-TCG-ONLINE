@echo off
setlocal
title Previa visual do novo tema - EDOPro

cd /d "%~dp0"

if not exist "build\mockup\edopro-mockup.exe" (
    echo A previa ainda nao foi compilada.
    echo Rode build.bat primeiro.
    echo.
    pause
    exit /b 1
)

rem Garante que as DLLs do MinGW64 sejam encontradas
if exist "C:\msys64\mingw64\bin" set "PATH=C:\msys64\mingw64\bin;%PATH%"

start "" "build\mockup\edopro-mockup.exe"
