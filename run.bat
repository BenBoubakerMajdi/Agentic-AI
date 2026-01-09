@echo off
echo 🚀 TP GL4IA - Agentic AI System
echo ================================

if not exist "venv\" (
    echo ❌ No virtual environment found. Run: python -m venv venv
    exit /b 1
)

call venv\Scripts\activate
echo ✅ Virtual environment activated

if not exist ".env" (
    echo ❌ No .env file found. Copy .env.example to .env and add your API key
    exit /b 1
)

python main.py %*