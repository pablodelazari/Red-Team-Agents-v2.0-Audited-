@echo off
title [WEEKLY UPDATE] Red Team Intelligence
color 0b

echo ========================================================
echo        ATUALIZANDO BASE DE CONHECIMENTO (GIT)
echo ========================================================
python update_intel.py
if %ERRORLEVEL% NEQ 0 (
    echo [ERRO] Falha ao baixar arquivos novos.
    pause
    exit /b
)

echo.
echo ========================================================
echo        RECONSTRUINDO INDICE VETORIAL (RAG)
echo ========================================================
echo Isso pode levar alguns minutos...
python build_vector_db.py

echo.
echo ========================================================
echo        TUDO PRONTO! AGENTE ATUALIZADO.
echo ========================================================
pause
