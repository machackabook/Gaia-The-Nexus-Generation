[CmdletBinding()]
param(
    [string]$RepositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
)

$ErrorActionPreference = "Stop"
$root = (Resolve-Path $RepositoryRoot).Path
Set-Location $root

$gradleFiles = Get-ChildItem -Path $root -Recurse -File -Include "*.gradle","*.gradle.kts" |
    Where-Object { $_.FullName -notmatch '[\\/](\.git|\.gradle|build|node_modules)[\\/]' }

if ($gradleFiles.Count -gt 0) {
    $wrapper = Join-Path $root "gradlew.bat"
    if (-not (Test-Path $wrapper)) {
        throw "Gradle project detected but gradlew.bat is missing. Refusing unpinned Gradle execution."
    }
    $probeTask = $env:GAIA_GRADLE_AUTH_PROBE_TASK
    if ([string]::IsNullOrWhiteSpace($probeTask)) {
        throw "Set GAIA_GRADLE_AUTH_PROBE_TASK to the project task that performs real authenticated dependency resolution."
    }
    $env:GAIA_GRADLE_AUTH_PROOF_PATH = "build/gaia-auth/authentication-proof.json"
    & $wrapper --no-daemon $probeTask
    if ($LASTEXITCODE -ne 0) {
        throw "Authenticated Gradle resolution task failed with exit code $LASTEXITCODE."
    }
}

$receipt = "build/gaia-auth/host-verification-receipt.json"
$requireProof = if ($gradleFiles.Count -gt 0) { "--require-runtime-proof" } else { $null }
$pyArgs = @("scripts/verify_gradle_repository_auth.py", "--evidence-path", $receipt)
if ($requireProof) { $pyArgs += $requireProof }

& python @pyArgs
if ($LASTEXITCODE -ne 0) {
    throw "GAIA Gradle authentication verification failed with exit code $LASTEXITCODE."
}

Write-Output "GAIASWINDOW_HOST_VERIFICATION_COMPLETE"
