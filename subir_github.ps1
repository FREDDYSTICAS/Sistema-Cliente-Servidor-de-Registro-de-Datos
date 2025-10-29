# Script PowerShell para subir el proyecto a GitHub
# Ejecutar: .\subir_github.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Subiendo proyecto a GitHub" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# Verificar que estamos en el directorio correcto
$currentDir = Get-Location
Write-Host "Directorio actual: $currentDir" -ForegroundColor Yellow

# Verificar estado de Git
Write-Host "`nVerificando estado de Git..." -ForegroundColor Cyan
git status

# Preguntar si continuar
$continuar = Read-Host "`n¿Deseas continuar y subir los archivos? (S/N)"
if ($continuar -ne "S" -and $continuar -ne "s") {
    Write-Host "Operacion cancelada." -ForegroundColor Red
    exit
}

# Agregar todos los archivos
Write-Host "`nAgregando archivos al staging area..." -ForegroundColor Cyan
git add .

# Ver qué se agregó
Write-Host "`nArchivos agregados:" -ForegroundColor Cyan
git status

# Crear commit
$mensajeCommit = Read-Host "`nIngresa el mensaje del commit (o presiona Enter para usar el mensaje por defecto)"
if ([string]::IsNullOrWhiteSpace($mensajeCommit)) {
    $mensajeCommit = "Initial commit: Sistema Cliente-Servidor de Registro de Datos"
}

Write-Host "`nCreando commit..." -ForegroundColor Cyan
git commit -m $mensajeCommit

# Verificar la rama
$branch = git branch --show-current
Write-Host "`nRama actual: $branch" -ForegroundColor Yellow

# Si es master, renombrar a main
if ($branch -eq "master") {
    Write-Host "Renombrando rama de 'master' a 'main'..." -ForegroundColor Cyan
    git branch -M main
    $branch = "main"
}

# Subir al repositorio
Write-Host "`nSubiendo cambios a GitHub..." -ForegroundColor Cyan
Write-Host "Esto puede pedirte credenciales de GitHub." -ForegroundColor Yellow
Write-Host "Usuario: Tu usuario de GitHub" -ForegroundColor Yellow
Write-Host "Contrasena: Tu Personal Access Token (no tu contrasena normal)" -ForegroundColor Yellow

git push -u origin $branch

Write-Host "`n========================================" -ForegroundColor Green
Write-Host "Proceso completado!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host "`nTu repositorio esta disponible en:" -ForegroundColor Cyan
Write-Host "https://github.com/FREDDYSTICAS/Sistema-Cliente-Servidor-de-Registro-de-Datos" -ForegroundColor Cyan

