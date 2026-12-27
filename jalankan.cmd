@echo off
setlocal
cd /d "%~dp0"
if exist "..\work\libs\streamlit\__init__.py" set "PYTHONPATH=%CD%\..\work\libs;%PYTHONPATH%"
if exist "..\work\infer\ultralytics\__init__.py" set "PYTHONPATH=%CD%\..\work\infer;%PYTHONPATH%"
set "YOLO_OFFLINE=true"
set "URL=http://127.0.0.1:8502"
curl.exe --noproxy "*" -fs --max-time 2 "%URL%/_stcore/health" | findstr /x "ok" >nul
if not errorlevel 1 (
    echo Streamlit sudah aktif di %URL%
    start "" "%URL%"
    exit /b 0
)
echo Biarkan terminal ini terbuka selama memakai web. Tekan Ctrl+C untuk berhenti.
python -m streamlit run app.py --global.developmentMode=false --server.address=127.0.0.1 --server.port=8502 --browser.serverAddress=127.0.0.1 --browser.gatherUsageStats=false
if errorlevel 1 pause
