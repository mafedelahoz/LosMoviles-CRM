# Script de inicio del frontend CRM
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   Frontend CRM - Iniciando Servidor" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Servidor corriendo en: http://localhost:3000" -ForegroundColor Green
Write-Host ""
Write-Host "Presiona Ctrl+C para detener el servidor" -ForegroundColor Yellow
Write-Host ""

Set-Location "c:\Users\santi\Documents\sisemp final\frontend"
python -m http.server 3000
