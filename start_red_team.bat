@echo off
TITLE Red Team Lab AI Launcher
COLOR 0A

echo ==================================================
echo       INICIANDO RED TEAM LAB - AI AGENT
echo ==================================================
echo.
echo [1/3] Verificando Ollama...
ollama list >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERRO] Ollama nao parece estar rodando ou instalado.
    echo Por favor, abra o aplicativo Ollama primeiro.
    pause
    exit /b
)
echo [OK] Ollama detectado.
echo.

echo [2/3] Verificando dependencias...
REM Assumindo que as dependencias ja foram instaladas via pip anterior.
REM Se quisesse garantir, poderia rodar: pip install -q ollama streamlit

echo [3/3] Iniciando Interface Grafica...
echo.
echo O navegador deve abrir automaticamente...
echo Pressione Ctrl+C nesta janela para encerrar o servidor.
echo.

streamlit run app.py

pause
