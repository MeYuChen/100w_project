#!/bin/bash

# 100万储蓄目标管理系统设置脚本
# 使用方法: ./setup_project.sh

echo "⚙️  设置100万储蓄目标管理系统..."

# 检查Node.js版本并设置PATH
echo "📋 检查Node.js版本..."
export PATH="$HOME/node-v20.16.0-linux-x64/bin:$PATH"
NODE_VERSION=$(node --version 2>/dev/null)
if [ $? -eq 0 ]; then
    echo "✅ Node.js版本: $NODE_VERSION"
else
    echo "❌ Node.js未找到，请先安装Node.js"
    exit 1
fi

# 设置后端虚拟环境
echo "🐍 设置Python虚拟环境..."
cd backend
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    echo "✅ 虚拟环境已创建"
else
    echo "✅ 虚拟环境已存在"
fi

# 激活虚拟环境并安装依赖
echo "📦 安装Python依赖..."
source .venv/bin/activate
pip install -r requirements.txt
echo "✅ Python依赖安装完成"

# 运行数据库迁移
echo "🗄️  运行数据库迁移..."
python manage.py makemigrations
python manage.py migrate
echo "✅ 数据库迁移完成"

# 创建超级用户（如果不存在）
echo "👤 创建超级用户..."
python manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('✅ 超级用户已创建 (用户名: admin, 密码: admin123)')
else:
    print('✅ 超级用户已存在')
"

# 设置前端依赖
echo "🎨 设置前端依赖..."
cd ../frontend
export PATH="$HOME/node-v20.16.0-linux-x64/bin:$PATH"
npm install
echo "✅ 前端依赖安装完成"

echo ""
echo "🎉 项目设置完成！"
echo "📝 现在可以运行 ./start_project.sh 启动项目"
echo ""
echo "📋 项目信息:"
echo "   - 前端: http://localhost:3000"
echo "   - 后端: http://localhost:8000"
echo "   - 管理员: http://localhost:8000/admin (admin/admin123)"
