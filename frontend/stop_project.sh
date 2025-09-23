#!/bin/bash
echo "🛑 停止项目服务..."
pkill -f "python manage.py runserver"
pkill -f "vue-cli-service serve"
echo "✅ 所有服务已停止"
