[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) {
    $python = Get-Command python3 -ErrorAction SilentlyContinue
}
if (-not $python) {
    Write-Error 'Python 3 is required to run Scripts/VerifyRepository.ps1.'
    exit 1
}

Push-Location $repoRoot
try {
    & $python.Source -m tools.repo_policy.check --strict-docs
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}
