@echo off
cd /d "%~dp0"
echo ========================================
echo   Frontend CRM - Iniciando Servidor
echo ========================================
echo.
echo Servidor corriendo en: http://localhost:3000
echo.
echo Presiona Ctrl+C para detener el servidor
echo.
python -m http.server 3000
pause
