# Script de inicio del servidor CRM
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   Backend CRM - Iniciando Servidor" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Servidor corriendo en: http://localhost:5000" -ForegroundColor Green
Write-Host ""
Write-Host "Presiona Ctrl+C para detener el servidor" -ForegroundColor Yellow
Write-Host ""

Set-Location "c:\Users\santi\Documents\sisemp final\backend"
python app.py
