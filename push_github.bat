@echo off
chcp 65001 >nul
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" scripts\github_device_push.py
) else (
  python scripts\github_device_push.py
)
pause
