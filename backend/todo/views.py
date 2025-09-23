from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.utils import timezone
from django.contrib.auth.models import User
from .models import TodoItem
from .serializers import TodoItemSerializer

class TodoItemViewSet(viewsets.ModelViewSet):
    """
    代办事项视图集，提供完整的CRUD操作：
    - 列出当前用户的所有代办事项
    - 创建新的代办事项
    - 查看单个代办事项详情
    - 更新代办事项（全量/部分更新）
    - 删除代办事项
    - 标记代办事项为已完成
    """
    serializer_class = TodoItemSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        """仅返回当前用户的代办事项，支持按类型和完成状态筛选"""
        # 如果没有认证用户，创建一个默认用户用于演示
        if not self.request.user.is_authenticated:
            user, created = User.objects.get_or_create(username='demo_user', defaults={'password': 'demo_password'})
            self.request.user = user
        queryset = TodoItem.objects.filter(user=self.request.user)
        
        # 支持查询参数筛选：类型和完成状态
        item_type = self.request.query_params.get('type')
        is_completed = self.request.query_params.get('completed')
        
        if item_type:
            queryset = queryset.filter(item_type=item_type)
        if is_completed is not None:
            queryset = queryset.filter(is_completed=is_completed.lower() == 'true')
            
        return queryset
    
    def perform_create(self, serializer):
        """创建时自动关联当前用户"""
        serializer.save(user=self.request.user)
    
    def partial_update(self, request, *args, **kwargs):
        """
        部分更新扩展：
        当标记为已完成时，自动记录完成时间
        """
        instance = self.get_object()
        is_completed = request.data.get('is_completed')
        
        # 如果是标记为已完成且之前未完成
        if is_completed and is_completed.lower() == 'true' and not instance.is_completed:
            request.data['completed_at'] = timezone.now()
        
        return super().partial_update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """删除前验证权限（确保只能删除自己的代办）"""
        instance = self.get_object()
        if instance.user != request.user:
            return Response(
                {"detail": "没有权限删除此代办事项"},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().destroy(request, *args, **kwargs)
