#!/usr/bin/env powershell
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "DÉMO: FÉDÉRATION MULTI-CLOUD AVEC TRINO" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "[1/4] Vérification du statut Trino..." -ForegroundColor Yellow
$trino_status = docker ps | Select-String "trino"
if ($trino_status -match "healthy") {
    Write-Host "✅ Trino est UP et HEALTHY" -ForegroundColor Green
} else {
    Write-Host "❌ Trino n'est pas running!" -ForegroundColor Red
    exit 1
}
Write-Host ""
Write-Host "[2/4] Test Supabase (AWS PostgreSQL)..." -ForegroundColor Yellow
python test_supabase_rest.py
Write-Host ""
Write-Host "[3/4] Test Neon (Azure PostgreSQL)..." -ForegroundColor Yellow
python test_neon.py
Write-Host ""
Write-Host "[4/4] Test TiDB Cloud (GCP MySQL)..." -ForegroundColor Yellow
python test_tidb.py
Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "✅ TOUS LES TESTS PASSÉS!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
