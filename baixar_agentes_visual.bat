@echo off
TITLE Baixando Agentes Red Team (Visual)
COLOR 0B

echo ==================================================
echo    BAIXANDO CEREBROS DIGITAIS (SEM CENSURA)
echo ==================================================
echo.
echo [1/2] Baixando Planner (DeepSeek Abliterated)...
echo Isso pode demorar (aprox 4.7 GB). Por favor aguarde.
echo.
ollama pull huihui_ai/deepseek-r1-abliterated:8b

echo.
echo [OK] Planner baixado!
echo.
echo ==================================================
echo.
echo [2/2] Baixando Coder (Qwen 2.5 Abliterated)...
echo Isso tambem pode demorar (aprox 4.5 GB).
echo.
ollama pull huihui_ai/qwen2.5-coder-abliterate:7b

echo.
echo ==================================================
echo    TUDO PRONTO! AGORA PODE RODAR O SISTEMA.
echo ==================================================
pause
