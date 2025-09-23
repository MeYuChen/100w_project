from rest_framework import generics, status, viewsets
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from .models import UserProfile
from .serializers import UserProfileSerializer, UserSerializer

class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    用户个人信息视图：
    - 获取当前登录用户的基本信息和扩展信息
    - 更新用户扩展信息（如总目标金额、风险偏好）
    """
    permission_classes = [AllowAny]
    
    def get_serializer_class(self):
        """根据操作类型返回对应的序列化器"""
        if self.request.method == 'GET':
            return UserProfileSerializer
        return UserProfileSerializer  # 更新时使用同一序列化器
    
    def get_object(self):
        """获取当前用户的扩展信息，不存在则自动创建"""
        # 如果没有认证用户，创建一个默认用户用于演示
        if not self.request.user.is_authenticated:
            user, created = User.objects.get_or_create(username='demo_user', defaults={'password': 'demo_password'})
            self.request.user = user
        profile, created = UserProfile.objects.get_or_create(user=self.request.user)
        return profile

class UserDetailView(generics.RetrieveAPIView):
    """获取当前用户的基础认证信息（用户名、邮箱等）"""
    permission_classes = [AllowAny]
    serializer_class = UserSerializer
    
    def get_object(self):
        # 如果没有认证用户，创建一个默认用户用于演示
        if not self.request.user.is_authenticated:
            user, created = User.objects.get_or_create(username='demo_user', defaults={'password': 'demo_password'})
            self.request.user = user
        return self.request.user

class UpdatePasswordView(generics.UpdateAPIView):
    """更新用户密码的视图"""
    permission_classes = [AllowAny]
    serializer_class = UserSerializer  # 复用用户序列化器
    
    def update(self, request, *args, **kwargs):
        # 如果没有认证用户，创建一个默认用户用于演示
        if not self.request.user.is_authenticated:
            user, created = User.objects.get_or_create(username='demo_user', defaults={'password': 'demo_password'})
            self.request.user = user
        user = self.request.user
        old_password = request.data.get('current_password')
        new_password = request.data.get('new_password')
        
        # 验证旧密码
        if not user.check_password(old_password):
            return Response(
                {"detail": "旧密码不正确"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # 验证新密码长度
        if len(new_password) < 8:
            return Response(
                {"detail": "新密码长度不能少于8位"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # 更新密码
        user.set_password(new_password)
        user.save()
        return Response({"detail": "密码更新成功"})


class UserViewSet(viewsets.ModelViewSet):
    """用户账户的CRUD操作"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny] # 允许匿名访问，方便演示

    def get_queryset(self):
        # 如果没有认证用户，创建一个默认用户用于演示
        if not self.request.user.is_authenticated:
            user, created = User.objects.get_or_create(username='demo_user', defaults={'password': 'demo_password'})
            self.request.user = user
        return User.objects.filter(id=self.request.user.id) # 只能查询自己的信息

    def perform_create(self, serializer):
        # 如果没有认证用户，创建一个默认用户用于演示
        if not self.request.user.is_authenticated:
            user, created = User.objects.get_or_create(username='demo_user', defaults={'password': 'demo_password'})
            self.request.user = user
        serializer.save()

class UserProfileViewSet(viewsets.ModelViewSet):
    """用户资料的CRUD操作"""
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [AllowAny] # 允许匿名访问，方便演示

    def get_queryset(self):
        # 如果没有认证用户，创建一个默认用户用于演示
        if not self.request.user.is_authenticated:
            user, created = User.objects.get_or_create(username='demo_user', defaults={'password': 'demo_password'})
            self.request.user = user
        return UserProfile.objects.filter(user=self.request.user) # 只能查询自己的资料

    def perform_create(self, serializer):
        # 如果没有认证用户，创建一个默认用户用于演示
        if not self.request.user.is_authenticated:
            user, created = User.objects.get_or_create(username='demo_user', defaults={'password': 'demo_password'})
            self.request.user = user
        serializer.save(user=self.request.user)
