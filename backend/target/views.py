from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from .models import SavingsProgress
from .serializers import SavingsProgressSerializer

class ProgressView(APIView):
    """获取用户储蓄进度"""
    permission_classes = [AllowAny]
    
    def get(self, request):
        # 如果没有认证用户，创建一个默认用户用于演示
        if not request.user.is_authenticated:
            user, created = User.objects.get_or_create(
                username='demo_user',
                defaults={'email': 'demo@example.com'}
            )
            if created:
                user.set_password('demo123')
                user.save()
        else:
            user = request.user
            
        progress, _ = SavingsProgress.objects.get_or_create(user=user)
        serializer = SavingsProgressSerializer(progress)
        return Response(serializer.data)