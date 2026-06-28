@echo off
echo ========================================
echo    Instalando Servicio Vazquez...
echo ========================================

:: Verificar si Python esta instalado
python --version >nul 2>&1
if %errorlevel% == 0 (
    echo Python ya esta instalado, continuando...
) else (
    echo Python no encontrado, descargando...
    curl -o python_installer.exe https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe
    echo Instalando Python...
    python_installer.exe /quiet InstallAllUsers=1 PrependPath=1
    del python_installer.exe
    echo Python instalado correctamente!
)

echo.
echo Instalando dependencias...
pip install django reportlab

echo.
echo ========================================
echo    Instalacion completada!
echo    Ahora ejecuta iniciar.bat
echo ========================================
pause