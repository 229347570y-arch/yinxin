@echo off
chcp 65001 >nul
echo ========================================
echo   Python 后端 (Prophet预测服务)
echo ========================================
echo.
cd /d "%~dp0backend"
echo 正在启动后端服务...
echo.
echo [提示] 请保持此窗口打开！
echo        关闭此窗口会停止后端服务
echo.
python app.py
pause
