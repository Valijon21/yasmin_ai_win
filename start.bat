@echo off
echo Jarvis Assistant ishga tushirilmoqda...
if not exist ".\venv\Scripts\python.exe" (
    echo XATOLIK: Virtual muhit (venv) topilmadi!
    pause
    exit /b 1
)
.\venv\Scripts\python.exe main.py
