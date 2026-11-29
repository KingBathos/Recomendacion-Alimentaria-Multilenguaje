@echo off
title NutriExpert - Interfaz Web y Servidor REST
echo ====================================================================
echo   SISTEMA EXPERTO DE PLANIFICACION ALIMENTARIA (NUTRIEXPERT)
echo   Iniciando Servidor Web y API REST...
echo ====================================================================
echo.
echo Abriendo la aplicacion en el navegador (http://127.0.0.1:8000)...
start http://127.0.0.1:8000
echo.
echo Presione Ctrl + C para detener el servidor.
echo.
py server.py
if errorlevel 1 (
    echo.
    echo Intentando con el comando 'python'...
    python server.py
)
pause
