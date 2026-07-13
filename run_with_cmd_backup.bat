@echo off
cd /d "%~dp0"
if not exist .venv (
    echo Creating .venv ...
    python -m venv .venv
)
call .venv\Scripts\activate.bat
python main.py
pause
