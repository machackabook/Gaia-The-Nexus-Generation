@echo off
setlocal EnableExtensions
set "GAIA_REPO_ROOT=C:\Users\Azaze\Gaia-The-Nexus-Generation"
set "GAIA_VERIFIER=%~dp0verify_gradle_repository_auth.py"
set "GAIA_EVIDENCE=%GAIA_REPO_ROOT%\build\gaia-auth\host-verification-receipt.json"
set "GAIA_PROOF=%GAIA_REPO_ROOT%\build\gaia-auth\authentication-proof.json"

if not exist "%GAIA_REPO_ROOT%\README.md" (
  echo [GAIA-AUTH] Repository root not found: %GAIA_REPO_ROOT%
  exit /b 2
)

if exist "%GAIA_REPO_ROOT%\gradlew.bat" (
  if not defined GAIA_GRADLE_AUTH_PROBE_TASK (
    echo [GAIA-AUTH] Gradle project detected. Set GAIA_GRADLE_AUTH_PROBE_TASK before running.
    exit /b 3
  )
  pushd "%GAIA_REPO_ROOT%"
  call gradlew.bat --no-daemon %GAIA_GRADLE_AUTH_PROBE_TASK%
  if errorlevel 1 (
    set "GAIA_RC=%ERRORLEVEL%"
    popd
    exit /b %GAIA_RC%
  )
  python "%GAIA_VERIFIER%" --root "%GAIA_REPO_ROOT%" --proof-path "%GAIA_PROOF%" --evidence-path "%GAIA_EVIDENCE%" --require-runtime-proof
  set "GAIA_RC=%ERRORLEVEL%"
  popd
  if not "%GAIA_RC%"=="0" exit /b %GAIA_RC%
) else (
  python "%GAIA_VERIFIER%" --root "%GAIA_REPO_ROOT%" --proof-path "%GAIA_PROOF%" --evidence-path "%GAIA_EVIDENCE%"
  if errorlevel 1 exit /b %ERRORLEVEL%
)

echo GAIASWINDOW_HOST_VERIFICATION_COMPLETE
exit /b 0
