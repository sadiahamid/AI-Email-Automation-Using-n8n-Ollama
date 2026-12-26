@echo off
REM Starts Ollama, n8n and the Streamlit form in 3 separate windows.
REM Keep all 3 windows open while using the form.

set OLLAMA_MODELS=E:\ollama\models

start "Ollama" cmd /k ollama serve
start "n8n" cmd /k n8n start

cd /d "%~dp0"
start "Form" cmd /k streamlit run form.py
