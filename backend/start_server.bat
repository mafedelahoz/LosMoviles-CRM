@echo off
cd /d "%~dp0"
echo ========================================
echo   Backend CRM - Iniciando Servidor
echo ========================================
echo.
echo Servidor corriendo en: http://localhost:5000
echo.
echo Presiona Ctrl+C para detener el servidor
echo.
python app.py
pause
