[CmdletBinding()]
param([string]$RepositoryRoot = "C:\Users\Azaze\Gaia-The-Nexus-Generation")
$ErrorActionPreference = "Stop"
$root = (Resolve-Path $RepositoryRoot).Path
$verifier = Join-Path $PSScriptRoot "verify_gradle_repository_auth.py"
$proof = Join-Path $root "build\gaia-auth\authentication-proof.json"
$receipt = Join-Path $root "build\gaia-auth\host-verification-receipt.json"
$probe = Join-Path $env:TEMP ("gaia-gradle-auth-detect-" + $PID + ".json")

# Let the shared Python verifier discover Gradle files with a pruned os.walk.
& python $verifier --root $root --proof-path $proof --evidence-path $probe
if ($LASTEXITCODE -ne 0) { throw "GAIA Gradle static policy check failed: exit $LASTEXITCODE" }
$discovery = Get-Content -LiteralPath $probe -Raw | ConvertFrom-Json
$hasGradle = $discovery.applicability -eq "APPLICABLE"

if ($hasGradle) {
    $wrapper = Join-Path $root "gradlew.bat"
    if (-not (Test-Path $wrapper)) { throw "Gradle project detected but gradlew.bat is missing; refusing unpinned Gradle execution." }
    $task = $env:GAIA_GRADLE_AUTH_PROBE_TASK
    if ([string]::IsNullOrWhiteSpace($task)) { throw "GAIA_GRADLE_AUTH_PROBE_TASK is required for authenticated dependency resolution." }
    $env:GAIA_GRADLE_AUTH_PROOF_PATH = "build/gaia-auth/authentication-proof.json"
    & $wrapper --no-daemon $task
    if ($LASTEXITCODE -ne 0) { throw "Authenticated Gradle resolution failed: exit $LASTEXITCODE" }
}

$pyArgs = @($verifier, "--root", $root, "--proof-path", $proof, "--evidence-path", $receipt)
if ($hasGradle) { $pyArgs += "--require-runtime-proof" }
& python @pyArgs
if ($LASTEXITCODE -ne 0) { throw "GAIA authentication gate failed: exit $LASTEXITCODE" }
Write-Output "GAIASWINDOW_HOST_VERIFICATION_COMPLETE"
