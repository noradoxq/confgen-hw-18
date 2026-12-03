@echo off
setlocal
set PYTHONPATH=%~dp0src
if /i "%1"=="test" (
    python -m unittest discover -s "%~dp0tests"
    goto :eof
)
python -m confgen %*