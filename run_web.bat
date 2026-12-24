@echo off
setlocal
cd /d "%~dp0"
if not exist ".demo" goto normal
call scripts\demo_windows.bat start
if errorlevel 1 goto error
:normal
set "PY=python"
set "PYOPT="
if exist ".venv\Scripts\python.exe" (
  set "PY=.venv\Scripts\python.exe"
) else (
  py -3.14 -V >nul 2>&1 && (
    set "PY=py"
    set "PYOPT=-3.14"
  )
)
if not exist "frontend\node_modules\vite" (
  echo Hay cai giao dien bang npm --prefix frontend ci
  goto error
)
"%PY%" %PYOPT% -c "import uvicorn" || goto error
"%PY%" %PYOPT% -X utf8 scripts\ensure_postgres.py || goto error
set "BG="
set "OPEN=--open"
if /i "%BROWSER%"=="none" (
  set "BG=/B"
  set "OPEN="
)
start "MovieRec Backend" %BG% "%PY%" %PYOPT% -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000
start "MovieRec Frontend" %BG% /D "%CD%\frontend" npm.cmd run dev -- --host 127.0.0.1 --port 5173 --strictPort %OPEN%
exit /b 0

:error
if /i not "%BROWSER%"=="none" pause
exit /b 1
