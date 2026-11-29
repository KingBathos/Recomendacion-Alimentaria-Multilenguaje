@echo off
title NutriExpert - Instalacion de Dependencias
echo ====================================================================
echo   SISTEMA EXPERTO DE PLANIFICACION ALIMENTARIA (NUTRIEXPERT)
echo   Instalando dependencias requeridas (FastAPI y Uvicorn)...
echo ====================================================================
echo.
py -m pip install -r python/requirements.txt
if errorlevel 1 (
    echo.
    echo Intentando con el comando 'python'...
    python -m pip install -r python/requirements.txt
)
echo.
echo Proceso finalizado.
pause
