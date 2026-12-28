@echo off
setlocal EnableExtensions
set "GAIA_REPO_ROOT=C:\Users\Azaze\Gaia-The-Nexus-Generation"
set "GAIA_VERIFIER=%~dp0verify_gradle_repository_auth.py"
set "GAIA_EVIDENCE=%GAIA_REPO_ROOT%\build\gaia-auth\host-verification-receipt.json"
set "GAIA_PROOF=%GAIA_REPO_ROOT%\build\gaia-auth\authentication-proof.json"

if not exist "%GAIA_REPO_ROOT%\README.md" goto :missing_root

if exist "%GAIA_REPO_ROOT%\gradlew.bat" goto :gradle_project
goto :verify

:gradle_project
if not defined GAIA_GRADLE_AUTH_PROBE_TASK goto :missing_task
pushd "%GAIA_REPO_ROOT%"
call gradlew.bat --no-daemon %GAIA_GRADLE_AUTH_PROBE_TASK%
if errorlevel 1 goto :gradle_failed
python "%GAIA_VERIFIER%" --root "%GAIA_REPO_ROOT%" --proof-path "%GAIA_PROOF%" --evidence-path "%GAIA_EVIDENCE%" --require-runtime-proof
if errorlevel 1 goto :proof_failed
popd
goto :success

:verify
python "%GAIA_VERIFIER%" --root "%GAIA_REPO_ROOT%" --proof-path "%GAIA_PROOF%" --evidence-path "%GAIA_EVIDENCE%" --require-runtime-proof
if errorlevel 1 goto :proof_failed
goto :success

:gradle_failed
set "GAIA_RC=%ERRORLEVEL%"
popd
exit /b %GAIA_RC%

:proof_failed
set "GAIA_RC=%ERRORLEVEL%"
exit /b %GAIA_RC%

:missing_root
echo [GAIA-AUTH] Repository root not found: %GAIA_REPO_ROOT%
exit /b 2

:missing_task
echo [GAIA-AUTH] Gradle wrapper detected. Set GAIA_GRADLE_AUTH_PROBE_TASK before running.
exit /b 3

:success
echo GAIASWINDOW_HOST_VERIFICATION_COMPLETE
exit /b 0
