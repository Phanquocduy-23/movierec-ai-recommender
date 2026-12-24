@echo off
rem Called inside the entry point's SETLOCAL. Keep these settings for run_web.bat.
chcp 65001 >nul
set "PYTHONUTF8=1"
set "PYTHONNOUSERSITE=1"
set "PYTHONUNBUFFERED=1"
set "PYTHONPATH="
set "PIP_DISABLE_PIP_VERSION_CHECK=1"
set "OPENBLAS_NUM_THREADS=2"
for %%V in (DATABASE_URL JWT_SECRET ARTIFACTS_DIR DATA_DIR MOVIEREC_PGDATA MOVIEREC_PGBIN CORS_ORIGINS PGSERVICE PGOPTIONS) do set "%%V="
set "DEMO_PY=.venv\Scripts\python.exe"
if "%~1"=="install" goto install
if "%~1"=="check" goto run
if "%~1"=="start" goto run
if "%~1"=="stop" goto run
exit /b 1

:install
echo MovieRec - Phan Quoc Duy - 235019 - G4.3
if exist ".demo\ready" goto run
if exist ".demo\root.txt" goto run
if exist ".demo" goto conflict
if exist "backend\.env" goto conflict
if exist ".venv" if not exist ".venv\movierec-g43" goto conflict
if exist "frontend\node_modules" if not exist ".venv\movierec-g43" goto conflict
py -3.14 -c "import sys,struct;print(sys.version);sys.exit(0 if struct.calcsize('P')==8 else 1)" || exit /b 1
node -e "console.log(process.version);process.exit(parseInt(process.versions.node)>=20?0:1)" || exit /b 1
where npm.cmd >nul || exit /b 1
if not exist "%DEMO_PY%" (
  py -3.14 -m venv .venv || exit /b 1
  > ".venv\movierec-g43" echo MovieRec G4.3
)
echo [1/3] Cai thu vien Python vao .venv...
"%DEMO_PY%" -m pip install --only-binary=:all: --require-hashes -r scripts\demo_win64.lock || exit /b 1
"%DEMO_PY%" -m pip check || exit /b 1
echo [2/3] Cai giao dien React...
call npm.cmd --prefix frontend ci --no-fund --no-audit || exit /b 1
echo [3/3] Kiem tra PostgreSQL, MovieLens va mo hinh...

:run
if not exist "%DEMO_PY%" goto missing
if "%~1"=="install" if not exist "frontend\node_modules\vite" goto missing
"%DEMO_PY%" -X utf8 scripts\demo_windows.py %~1
exit /b %errorlevel%

:conflict
echo Da co cau hinh hoac thu vien cu. Hay giai nen vao thu muc moi.
exit /b 1

:missing
echo Thieu moi truong chay. Hay cai bang CAI_DAT_DEMO.bat trong ban giai nen moi.
exit /b 1
