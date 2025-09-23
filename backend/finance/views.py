from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from .models import FinanceRecord
from .serializers import FinanceRecordSerializer

class FinanceRecordViewSet(viewsets.ModelViewSet):
    """收支记录的CRUD操作"""
    serializer_class = FinanceRecordSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        # 如果没有认证用户，使用演示用户
        if not self.request.user.is_authenticated:
            user, _ = User.objects.get_or_create(
                username='demo_user',
                defaults={'email': 'demo@example.com'}
            )
        else:
            user = self.request.user
        return FinanceRecord.objects.filter(user=user)

    def perform_create(self, serializer):
        # 如果没有认证用户，使用演示用户
        if not self.request.user.is_authenticated:
            user, _ = User.objects.get_or_create(
                username='demo_user',
                defaults={'email': 'demo@example.com'}
            )
        else:
            user = self.request.user
        serializer.save(user=user)