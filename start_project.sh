#!/bin/bash

# 100万储蓄目标管理系统启动脚本
# 使用方法: ./start_project.sh

# 定义项目根目录
PROJECT_ROOT="$(dirname "$(readlink -f "$0")")"
BACKEND_DIR="$PROJECT_ROOT/backend"
FRONTEND_DIR="$PROJECT_ROOT/frontend"
NODE_PATH="$HOME/node-v20.16.0-linux-x64/bin"

# 停止所有正在运行的后台进程
cleanup() {
    echo ""
    echo "🛑 正在停止所有后台服务..."
    kill $(jobs -p) 2>/dev/null
    echo "✅ 所有服务已停止。"
    exit 0
}

trap cleanup SIGINT SIGTERM

echo "🚀 启动100万储蓄目标管理系统..."

# 检查Node.js版本
echo "📋 检查Node.js版本..."
export PATH="$NODE_PATH:$PATH"
NODE_VERSION=$(node --version 2>/dev/null)
if [[ "$NODE_VERSION" == v20.* ]]; then
    echo "✅ Node.js版本: $NODE_VERSION"
else
    echo "❌ Node.js版本不正确或未安装。当前: $NODE_VERSION，需要 v20.x。"
    echo "请运行 './setup_project.sh' 进行初始化设置。"
    exit 1
fi

# 检查Python虚拟环境
echo "📋 检查Python虚拟环境..."
if [ ! -d "$BACKEND_DIR/.venv" ]; then
    echo "❌ Python虚拟环境未找到。请运行 './setup_project.sh' 进行初始化设置。"
    exit 1
fi

# 启动后端服务器
echo "🔧 启动后端服务器 (Django)..."
cd "$BACKEND_DIR" || exit
source .venv/bin/activate
python manage.py runserver 0.0.0.0:8000 &
DJANGO_PID=$!
echo "✅ 后端服务器已启动 (PID: $DJANGO_PID)"

echo "⏳ 等待后端服务器启动..."
sleep 5

# 检查后端API是否可用
if curl -s http://localhost:8000/api/target/progress/ > /dev/null; then
    echo "✅ 后端API测试成功"
else
    echo "❌ 后端API测试失败。请检查后端日志。"
    cleanup
fi

# 启动前端服务器
echo "🎨 启动前端服务器 (Vue.js)..."
cd "$FRONTEND_DIR" || exit
export PATH="$NODE_PATH:$PATH"
npm run serve &
VUE_PID=$!
echo "✅ 前端服务器已启动 (PID: $VUE_PID)"

echo "⏳ 等待前端服务器启动..."
sleep 15

# 自动检测前端端口 - 优先检测最新启动的端口
FRONTEND_PORT=""
echo "🔍 检测前端服务器端口..."

# 等待前端完全启动
sleep 5

# 按优先级检测端口（从高到低，因为新启动的服务器通常会使用更高的端口）
for port in 3005 3004 3003 3002 3001 3000; do
    if curl -s http://localhost:$port > /dev/null; then
        # 检查是否是我们刚启动的进程
        if ss -tlnp | grep ":$port" | grep -q "pid=$VUE_PID"; then
            FRONTEND_PORT=$port
            echo "✅ 检测到前端服务器运行在端口: $port"
            break
        fi
    fi
done

# 如果没有找到对应的进程，就使用第一个可用的端口
if [ -z "$FRONTEND_PORT" ]; then
    for port in 3002 3001 3000; do
        if curl -s http://localhost:$port > /dev/null; then
            FRONTEND_PORT=$port
            echo "✅ 检测到前端服务器运行在端口: $port"
            break
        fi
    done
fi

if [ -n "$FRONTEND_PORT" ]; then
    echo "✅ 前端服务器测试成功 (端口: $FRONTEND_PORT)"
else
    echo "❌ 前端服务器测试失败。请检查前端日志。"
    cleanup
fi

echo ""
echo "🎉 项目启动成功！"
echo "📱 前端应用: http://localhost:$FRONTEND_PORT"
echo "🔧 后端API: http://localhost:8000"
echo "📊 API测试: http://localhost:8000/api/target/progress/"
echo "📋 后端根路径: http://localhost:8000/"
echo "🔐 管理员后台: http://localhost:8000/admin/ (admin/admin123)"
echo ""
echo "💡 按 Ctrl+C 停止所有服务"

wait $DJANGO_PID $VUE_PID
