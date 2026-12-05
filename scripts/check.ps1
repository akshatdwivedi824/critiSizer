<#
Run every local check in one go: Docker, database, migrations, lint, tests.

  .\scripts\check.ps1           # checks only
  .\scripts\check.ps1 -Serve    # checks, then seed and open the site locally

Stops at the first problem and says what to do.
#>
param([switch]$Serve)
$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)

function Step($n, $text) { Write-Host "`n[$n/6] $text" -ForegroundColor Cyan }
function Fail($text) { Write-Host "`nFAILED: $text" -ForegroundColor Red; exit 1 }
function Run($what) {
    & $what[0] $what[1..($what.Length - 1)]
    if ($LASTEXITCODE -ne 0) { Fail ("'" + ($what -join ' ') + "' exited with $LASTEXITCODE") }
}

Step 1 "Docker Desktop"
docker info *> $null
if ($LASTEXITCODE -ne 0) {
    $exe = Join-Path $Env:ProgramFiles "Docker\Docker\Docker Desktop.exe"
    if (-not (Test-Path $exe)) { Fail "Docker Desktop is not installed or not running. Start it and run this again." }
    Write-Host "Starting Docker Desktop (up to 2 minutes)..."
    Start-Process $exe
    $deadline = (Get-Date).AddMinutes(2)
    do { Start-Sleep 3; docker info *> $null } while ($LASTEXITCODE -ne 0 -and (Get-Date) -lt $deadline)
    if ($LASTEXITCODE -ne 0) { Fail "Docker did not start. Open Docker Desktop, wait for 'Engine running', then run this again." }
}
Write-Host "Docker is running."

Step 2 "Postgres and Redis"
Run @("docker", "compose", "up", "-d", "postgres", "redis")
$deadline = (Get-Date).AddMinutes(1)
do {
    Start-Sleep 2
    $states = docker compose ps --format "{{.Service}} {{.Health}}" postgres redis
    $ready = ($states | Where-Object { $_ -match "healthy$" -and $_ -notmatch "unhealthy" }).Count -eq 2
} while (-not $ready -and (Get-Date) -lt $deadline)
if (-not $ready) { Fail "Postgres or Redis is not healthy. Run 'docker compose logs postgres redis'." }
Write-Host "Both healthy."

Step 3 "Dependencies"
Run @("uv", "sync")

Step 4 "Migrations"
Run @("uv", "run", "alembic", "upgrade", "head")

Step 5 "Lint"
Run @("uv", "run", "ruff", "check", ".")

Step 6 "Tests"
Run @("uv", "run", "pytest", "-x", "-q")

Write-Host "`nAll checks passed." -ForegroundColor Green

if ($Serve) {
    Write-Host "`nSeeding and starting the site on http://127.0.0.1:8000 (Ctrl+C to stop)..."
    Run @("uv", "run", "python", "scripts/seed.py")
    Start-Process "http://127.0.0.1:8000/"
    uv run uvicorn critisizer.main:app
}
