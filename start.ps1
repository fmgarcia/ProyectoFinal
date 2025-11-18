# Script para iniciar el proyecto Boston Housing

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  Boston Housing Price Prediction - Inicio del Servidor" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Verificar Python
Write-Host "Verificando instalación de Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python encontrado: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python no encontrado. Por favor, instala Python 3.8 o superior." -ForegroundColor Red
    exit 1
}

# Verificar si existe venv
if (Test-Path "venv") {
    Write-Host "✓ Entorno virtual encontrado" -ForegroundColor Green
    
    # Activar venv
    Write-Host "Activando entorno virtual..." -ForegroundColor Yellow
    & ".\venv\Scripts\Activate.ps1"
} else {
    Write-Host "⚠ Entorno virtual no encontrado" -ForegroundColor Yellow
    Write-Host "  Creando entorno virtual..." -ForegroundColor Yellow
    python -m venv venv
    
    Write-Host "  Activando entorno virtual..." -ForegroundColor Yellow
    & ".\venv\Scripts\Activate.ps1"
    
    Write-Host "  Instalando dependencias..." -ForegroundColor Yellow
    pip install -r requirements.txt
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  Iniciando servidor Flask..." -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Cambiar al directorio backend e iniciar el servidor
Set-Location backend
python app.py
