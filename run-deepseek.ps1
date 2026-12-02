# Run from any directory; additional arguments are forwarded to duopoly.py.
# Default is one round (about two API calls). Use --rounds 30 for a smoke run.
$ErrorActionPreference = 'Stop'
$env:PYTHONUTF8 = '1'
$localUv = Join-Path $PSScriptRoot '.tools\Scripts\uv.exe'
$uvCommand = if (Test-Path $localUv) { $localUv } else { 'uv' }
Push-Location (Join-Path $PSScriptRoot 'algorithmic-pricing-llms')
try {
    & $uvCommand run python experiments_synthetic/duopoly.py --provider openai-compatible --model deepseek-flash --rounds 1 --plot-every 0 @args
    if ($LASTEXITCODE -ne 0) { throw "Experiment exited with code $LASTEXITCODE" }
} finally {
    Pop-Location
}
