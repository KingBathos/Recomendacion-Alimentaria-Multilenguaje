@echo off
title NutriExpert - Consola Interactiva (CLI)
echo ====================================================================
echo   SISTEMA EXPERTO DE PLANIFICACION ALIMENTARIA (NUTRIEXPERT)
echo   Iniciando Consola por Terminal...
echo ====================================================================
echo.
py python/src/main.py
if errorlevel 1 (
    echo.
    echo Intentando con el comando 'python'...
    python python/src/main.py
)
pause
