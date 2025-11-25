# Script para iniciar todo el sistema desde cero
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  INICIANDO SISTEMA COMPLETO" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$workspaceRoot = "c:\Users\santi\Documents\sisemp final"

# Iniciar Backend (Flask en puerto 5000)
Write-Host "[1/4] Iniciando Backend en puerto 5000..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$workspaceRoot\backend'; python app.py"
Start-Sleep -Seconds 2

# Iniciar Frontend (HTTP Server en puerto 8080)
Write-Host "[2/4] Iniciando Frontend en puerto 8080..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$workspaceRoot\frontend'; python -m http.server 8080"
Start-Sleep -Seconds 2

# Iniciar Landing (HTTP Server en puerto 8081)
Write-Host "[3/4] Iniciando Landing en puerto 8081..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$workspaceRoot\landing'; python -m http.server 8081"
Start-Sleep -Seconds 2

# Iniciar Chat Server (Flask en puerto 5001)
Write-Host "[4/4] Iniciando Chat Server en puerto 5001..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$workspaceRoot\landing'; python chat-server.py"
Start-Sleep -Seconds 2

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  TODOS LOS SERVIDORES INICIADOS" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Backend CRM:     http://localhost:5000" -ForegroundColor Yellow
Write-Host "Frontend CRM:    http://localhost:8080" -ForegroundColor Yellow
Write-Host "Landing Page:    http://localhost:8081" -ForegroundColor Yellow
Write-Host "Chat Server:     http://localhost:5001" -ForegroundColor Yellow
Write-Host ""
Write-Host "Presiona Ctrl+C para salir o cierra esta ventana" -ForegroundColor Gray

# Mantener el script abierto
Read-Host "Presiona Enter para cerrar"
