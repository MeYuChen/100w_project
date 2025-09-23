from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile

class UserSerializer(serializers.ModelSerializer):
    """用户基础信息序列化器（用户名、邮箱等）"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id', 'username']  # 用户名不可修改

class UserProfileSerializer(serializers.ModelSerializer):
    """用户扩展信息序列化器（包含关联的基础用户信息）"""
    user = UserSerializer(read_only=True)  # 嵌套显示用户基础信息
    total_target = serializers.DecimalField(
        max_digits=12, 
        decimal_places=2,
        help_text="总储蓄目标金额（默认1000000.00）"
    )
    
    class Meta:
        model = UserProfile
        fields = ['id', 'user', 'total_target', 'risk_level', 'created_at']
        read_only_fields = ['id', 'created_at']  # 这些字段不可直接修改