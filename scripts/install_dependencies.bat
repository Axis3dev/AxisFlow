@echo off
python --version >nul 2>nul || (echo Python no encontrado & exit /b 1)
python -m venv .venv
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python scripts\setup_environment.py
python scripts\create_database.py
echo Instalacion completada.
