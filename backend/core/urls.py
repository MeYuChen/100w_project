"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

def api_root(request):
    """API根路径视图"""
    return JsonResponse({
        'message': '100万储蓄目标管理系统 API',
        'version': '1.0.0',
        'endpoints': {
            'admin': '/admin/',
            'api_docs': '/api/',
            'authentication': {
                'token': '/api/token/',
                'refresh': '/api/token/refresh/'
            },
            'modules': {
                'users': '/api/users/',
                'finance': '/api/finance/',
                'target': '/api/target/',
                'todo': '/api/todo/'
            }
        },
        'frontend_note': '前端端口动态分配，请查看启动脚本输出的实际端口'
    })

urlpatterns = [
    # API根路径
    path('', api_root, name='api_root'),
    path('api/', api_root, name='api_root_alt'),
    
    # 管理员后台
    path('admin/', admin.site.urls),
    
    # JWT认证接口
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # 各模块API路由
    path('api/users/', include('users.urls')),          # 用户模块
    path('api/finance/', include('finance.urls')),      # 财务模块
    path('api/target/', include('target.urls')),        # 进度条模块
    path('api/todo/', include('todo.urls')),            # 代办模块
]
