@echo off
setlocal
cd /d "%~dp0" || exit /b 1
call scripts\demo_windows.bat install
set "result=%errorlevel%"
if not "%result%"=="0" echo Xem docs\defense\g43\HUONG_DAN_CAI_DAT.pdf
if /i not "%BROWSER%"=="none" pause
exit /b %result%
