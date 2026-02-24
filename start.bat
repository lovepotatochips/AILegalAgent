@echo off
echo ========================================
echo AI法律助手 - 启动脚本
echo ========================================

echo.
echo [1] 启动后端服务
echo [2] 启动前端服务
echo [3] 启动全部服务
echo [4] 使用Docker启动
echo [0] 退出
echo.

set /p choice=请选择操作:

if "%choice%"=="1" goto start_backend
if "%choice%"=="2" goto start_frontend
if "%choice%"=="3" goto start_all
if "%choice%"=="4" goto start_docker
if "%choice%"=="0" goto end

:start_backend
echo.
echo 正在启动后端服务...
cd backend
if not exist venv (
    echo 创建虚拟环境...
    python -m venv venv
)
call venv\Scripts\activate
echo 安装依赖...
pip install -r requirements.txt
echo 启动FastAPI服务...
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
goto end

:start_frontend
echo.
echo 正在启动前端服务...
cd frontend
if not exist node_modules (
    echo 安装依赖...
    call npm install
)
echo 启动Vite开发服务器...
call npm run dev
goto end

:start_all
echo.
echo 正在启动全部服务...
start "后端服务" cmd /k "cd backend && venv\Scripts\activate && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
timeout /t 5 /nobreak >nul
start "前端服务" cmd /k "cd frontend && npm run dev"
echo 后端服务: http://localhost:8000
echo 前端服务: http://localhost:3000
echo.
goto end

:start_docker
echo.
echo 使用Docker启动服务...
docker-compose up -d
echo.
echo 服务已启动:
echo 后端服务: http://localhost:8000
echo 前端服务: http://localhost:3000
echo 查看日志: docker-compose logs -f
echo 停止服务: docker-compose down
goto end

:end
pause
