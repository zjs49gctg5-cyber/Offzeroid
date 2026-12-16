@echo off
setlocal DisableDelayedExpansion
chcp 65001 >nul
set "PYTHONUTF8=1"
if not defined APPLIO_DIR set "APPLIO_DIR=%~dp0..\Applio"
if not exist "%APPLIO_DIR%\core.py" set /p "APPLIO_DIR=Applio folder containing core.py: "
set "APPLIO_DIR=%APPLIO_DIR:"=%"
set "PY=%APPLIO_DIR%\env\python.exe"
if not exist "%PY%" set "PY=%APPLIO_DIR%\.venv\Scripts\python.exe"
if not exist "%PY%" (
 echo Applio Python environment not found. See README.md.
 pause
 exit /b 1
)
if "%~1"=="" (
 "%PY%" -B "%~dp0tool\convert.py"
) else (
 "%PY%" -B "%~dp0tool\convert.py" "%~f1"
)
set "RESULT=%ERRORLEVEL%"
pause
exit /b %RESULT%
