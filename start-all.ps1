# 价格监控系统启动脚本

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  价格监控系统 - 一键启动" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 1. 启动 Python 后端 (Prophet 预测服务)
Write-Host "[1/2] 启动 Python 后端服务..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd d:\vs\beifen\monitor\backend; python app.py" -WindowStyle Normal
Start-Sleep -Seconds 2

# 2. 启动前端开发服务器
Write-Host "[2/2] 启动前端开发服务器..." -ForegroundColor Yellow
cd d:\vs\beifen\monitor
npm run dev

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  服务启动完成！" -ForegroundColor Green
Write-Host "  前端地址: http://localhost:5173" -ForegroundColor Green
Write-Host "  Python后端: http://localhost:8000" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
