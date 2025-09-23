from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserProfileView, UserDetailView, UpdatePasswordView, UserViewSet, UserProfileViewSet

# 注册视图集，自动生成CRUD路由
router = DefaultRouter()
router.register('', UserViewSet, basename='user')
router.register('profile', UserProfileViewSet, basename='user-profile-set')

urlpatterns = [
    # 包含自动生成的路由
    path('', include(router.urls)),
    # 获取/更新用户扩展信息（总目标/风险偏好等）
    path('profile/', UserProfileView.as_view(), name='user-profile'),
    # 获取用户基础信息（用户名/邮箱等）
    path('detail/', UserDetailView.as_view(), name='user-detail'),
    # 更新密码接口
    path('password/', UpdatePasswordView.as_view(), name='update-password'),
]
