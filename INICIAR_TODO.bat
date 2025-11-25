@echo off
echo ========================================
echo   INICIANDO SISTEMA COMPLETO
echo ========================================
echo.

REM Iniciar Backend (Flask en puerto 5000)
echo [1/3] Iniciando Backend en puerto 5000...
start "Backend CRM" cmd /k "cd /d "%~dp0backend" && python app.py"
timeout /t 2 /nobreak >nul

REM Iniciar Frontend (HTTP Server en puerto 8080)
echo [2/3] Iniciando Frontend en puerto 8080...
start "Frontend CRM" cmd /k "cd /d "%~dp0frontend" && python -m http.server 8080"
timeout /t 2 /nobreak >nul

REM Iniciar Landing (HTTP Server en puerto 8081)
echo [3/3] Iniciando Landing en puerto 8081...
start "Landing Page" cmd /k "cd /d "%~dp0landing" && python -m http.server 8081"
timeout /t 2 /nobreak >nul

REM Iniciar Chat Server (Flask en puerto 5001)
echo [4/4] Iniciando Chat Server en puerto 5001...
start "Chat Server" cmd /k "cd /d "%~dp0landing" && python chat-server.py"
timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo   TODOS LOS SERVIDORES INICIADOS
echo ========================================
echo.
echo Backend CRM:     http://localhost:5000
echo Frontend CRM:    http://localhost:8080
echo Landing Page:    http://localhost:8081
echo Chat Server:     http://localhost:5001
echo.
echo Presiona cualquier tecla para salir...
pause >nul
