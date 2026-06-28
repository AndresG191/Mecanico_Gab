@echo off
echo ========================================
echo    Iniciando Servicio Vazquez...
echo ========================================

cd /d "%~dp0"
start "" "http://localhost:8000"
python manage.py runserver

pause