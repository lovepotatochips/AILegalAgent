#!/bin/bash

echo "========================================"
echo "AI法律助手 - 启动脚本"
echo "========================================"
echo ""
echo "[1] 启动后端服务"
echo "[2] 启动前端服务"
echo "[3] 启动全部服务"
echo "[4] 使用Docker启动"
echo "[0] 退出"
echo ""

read -p "请选择操作: " choice

case $choice in
    1)
        echo ""
        echo "正在启动后端服务..."
        cd backend
        if [ ! -d "venv" ]; then
            echo "创建虚拟环境..."
            python3 -m venv venv
        fi
        source venv/bin/activate
        echo "安装依赖..."
        pip install -r requirements.txt
        echo "启动FastAPI服务..."
        uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
        ;;
    2)
        echo ""
        echo "正在启动前端服务..."
        cd frontend
        if [ ! -d "node_modules" ]; then
            echo "安装依赖..."
            npm install
        fi
        echo "启动Vite开发服务器..."
        npm run dev
        ;;
    3)
        echo ""
        echo "正在启动全部服务..."
        cd backend
        source venv/bin/activate
        uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
        BACKEND_PID=$!
        cd ../frontend
        npm run dev &
        FRONTEND_PID=$!
        echo "后端服务: http://localhost:8000"
        echo "前端服务: http://localhost:3000"
        wait $BACKEND_PID $FRONTEND_PID
        ;;
    4)
        echo ""
        echo "使用Docker启动服务..."
        docker-compose up -d
        echo ""
        echo "服务已启动:"
        echo "后端服务: http://localhost:8000"
        echo "前端服务: http://localhost:3000"
        echo "查看日志: docker-compose logs -f"
        echo "停止服务: docker-compose down"
        ;;
    0)
        exit 0
        ;;
    *)
        echo "无效的选择"
        exit 1
        ;;
esac
