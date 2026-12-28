[CmdletBinding()]
param([string]$RepositoryRoot = "C:\Users\Azaze\Gaia-The-Nexus-Generation")
$ErrorActionPreference = "Stop"
$root = (Resolve-Path $RepositoryRoot).Path
$verifier = Join-Path $PSScriptRoot "verify_gradle_repository_auth.py"
$proof = Join-Path $root "build\gaia-auth\authentication-proof.json"
$receipt = Join-Path $root "build\gaia-auth\host-verification-receipt.json"

Write-Output "GAIA_AUTH_HOST_START"
& python $verifier --root $root --proof-path $proof --evidence-path $receipt
if ($LASTEXITCODE -ne 0) { throw "GAIA Gradle static policy check failed: exit $LASTEXITCODE" }
$discovery = Get-Content -LiteralPath $receipt -Raw | ConvertFrom-Json

if ($discovery.applicability -eq "APPLICABLE") {
    $wrapper = Join-Path $root "gradlew.bat"
    if (-not (Test-Path $wrapper)) { throw "Gradle project detected but gradlew.bat is missing; refusing unpinned Gradle execution." }
    $task = $env:GAIA_GRADLE_AUTH_PROBE_TASK
    if ([string]::IsNullOrWhiteSpace($task)) { throw "GAIA_GRADLE_AUTH_PROBE_TASK is required for authenticated dependency resolution." }
    $env:GAIA_GRADLE_AUTH_PROOF_PATH = "build/gaia-auth/authentication-proof.json"
    & $wrapper --no-daemon $task
    if ($LASTEXITCODE -ne 0) { throw "Authenticated Gradle resolution failed: exit $LASTEXITCODE" }
    & python $verifier --root $root --proof-path $proof --evidence-path $receipt --require-runtime-proof
    if ($LASTEXITCODE -ne 0) { throw "GAIA runtime authentication proof failed: exit $LASTEXITCODE" }
}

Write-Output "GAIASWINDOW_HOST_VERIFICATION_COMPLETE"
