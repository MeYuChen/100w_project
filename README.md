# 100万储蓄目标管理系统

一个基于 Django + Vue.js 的储蓄目标管理系统，帮助用户管理和跟踪储蓄进度，实现100万储蓄目标。

## 🚀 快速开始

### 1. 项目设置（首次运行）
```bash
./setup_project.sh
```
这个脚本会：
- 检查并安装 Node.js v20.16.0
- 创建 Python 虚拟环境并安装后端依赖
- 运行 Django 数据库迁移
- 创建管理员用户（admin/admin123）
- 安装前端 Node.js 依赖

### 2. 启动项目
```bash
./start_project.sh
```
这个脚本会：
- 检查 Node.js 版本和 Python 虚拟环境
- 启动 Django 后端服务器（http://localhost:8000）
- 启动 Vue.js 前端开发服务器（动态端口）
- 自动检测前端端口并提供准确的访问地址

### 3. 停止项目
在运行 `start_project.sh` 的终端中按 `Ctrl+C` 即可停止所有服务。

## 📱 访问地址

- **前端应用**: 查看启动脚本输出的实际端口（通常是 http://localhost:3001-3003）
- **后端API**: http://localhost:8000
- **API测试**: http://localhost:8000/api/target/progress/
- **后端根路径**: http://localhost:8000/（查看API信息）
- **管理员后台**: http://localhost:8000/admin
  - 用户名: `admin`
  - 密码: `admin123`

## 🛠️ 手动启动（如果需要）

### 后端服务器
```bash
cd backend
source .venv/bin/activate
python manage.py runserver 0.0.0.0:8000
```

### 前端服务器
```bash
cd frontend
export PATH="$HOME/node-v20.16.0-linux-x64/bin:$PATH"
npm run serve
```

## 📋 系统要求

- **Node.js**: v20.16.0+
- **Python**: 3.8+
- **数据库**: SQLite（默认）

## 🔧 功能特性

- ✅ 储蓄进度跟踪
- ✅ 收支记录管理
- ✅ 待办事项管理
- ✅ 用户资料管理
- ✅ 目标设定和监控
- ✅ 数据可视化
- ✅ 响应式设计

## 📊 API端点

### 核心API
- `GET /` 或 `GET /api/` - API信息和端点列表
- `GET /api/target/progress/` - 获取储蓄进度
- `POST /api/finance/records/` - 创建收支记录
- `GET /api/finance/records/` - 获取收支记录列表

### 认证API
- `POST /api/token/` - 获取JWT令牌
- `POST /api/token/refresh/` - 刷新JWT令牌

### 模块API
- `GET /api/users/` - 用户模块
- `GET /api/finance/` - 财务模块
- `GET /api/target/` - 目标模块
- `GET /api/todo/` - 待办模块

## 🐛 故障排除

### 前端编译错误
如果遇到Babel或Vue CLI相关错误：
1. 确保使用正确的Node.js版本：`node --version` 应显示 v20.16.0
2. 重新安装依赖：
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Node.js版本问题
如果遇到Node.js版本错误，确保使用正确的PATH：
```bash
export PATH="$HOME/node-v20.16.0-linux-x64/bin:$PATH"
node --version  # 应该显示 v20.16.0
```

### 端口占用
- 后端端口被占用：脚本会自动处理，无需手动修改
- 前端端口被占用：Vue CLI会自动选择下一个可用端口（3001, 3002, 3003等）
- 手动修改端口：编辑 `frontend/vue.config.js` 中的 `port` 配置

### 数据库问题
重新运行迁移：
```bash
cd backend
source .venv/bin/activate
python manage.py makemigrations
python manage.py migrate
```

### 匿名用户错误
如果遇到 `AnonymousUser` 相关错误，这是正常的，系统会自动创建演示用户。

## 📝 开发说明

### 技术栈
- **后端**: Django 4.2 + Django REST Framework
- **前端**: Vue.js 3 + Element Plus + Vue Router
- **数据库**: SQLite（开发环境）
- **认证**: JWT（JSON Web Tokens）
- **跨域**: CORS支持

### 项目结构
```
100w_project/
├── backend/                 # Django后端
│   ├── core/               # 核心设置
│   ├── finance/            # 财务模块
│   ├── target/             # 目标模块
│   ├── todo/               # 待办模块
│   ├── users/              # 用户模块
│   └── manage.py           # Django管理命令
├── frontend/               # Vue.js前端
│   ├── src/
│   │   ├── components/     # Vue组件
│   │   ├── views/          # 页面视图
│   │   ├── router/         # 路由配置
│   │   └── main.js         # 入口文件
│   └── package.json        # 前端依赖
├── setup_project.sh        # 项目初始化脚本
├── start_project.sh        # 项目启动脚本
└── README.md               # 项目说明
```

### 核心功能
- **储蓄进度跟踪**: 实时显示储蓄进度和阶段目标
- **收支记录**: 记录收入和支出，自动更新进度
- **目标管理**: 设定和监控储蓄目标
- **数据可视化**: 使用Element Plus组件展示数据
- **响应式设计**: 支持多种设备访问

## 🎯 使用指南

1. **首次使用**: 运行 `./setup_project.sh` 进行初始化
2. **日常使用**: 运行 `./start_project.sh` 启动系统
3. **查看进度**: 访问前端应用查看醒目的100万进度条
4. **功能模块**: 使用标签页切换不同功能模块：
   - **收支记录**: 添加收入和支出记录
   - **记录查询**: 查看历史收支记录和统计分析
   - **进度跟踪**: 查看储蓄进度详情
   - **待办管理**: 管理储蓄相关任务和目标
   - **用户管理**: 管理个人资料和账户设置
5. **管理数据**: 访问Django管理员后台管理数据

## 🎨 新界面特色

- **醒目的顶部进度条**: 长条状进度条显示100万储蓄目标进度
- **模块化设计**: 标签页切换不同功能，每个模块都是必备功能
- **现代化UI**: 使用Element Plus组件库，响应式设计
- **实时数据**: 添加记录后自动刷新进度显示

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

本项目采用 MIT 许可证。