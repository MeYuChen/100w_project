from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    """用户扩展信息"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    total_target = models.DecimalField(max_digits=12, decimal_places=2, default=1000000)  # 100万目标
    risk_level = models.SmallIntegerField(default=2)  # 1-保守, 2-稳健, 3-激进
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}的财务档案"