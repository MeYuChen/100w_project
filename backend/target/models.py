from django.db import models
from django.contrib.auth.models import User

class SavingsProgress(models.Model):
    """储蓄进度记录"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='savings_progress')
    current_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)  # 当前累计
    stage_target = models.DecimalField(max_digits=12, decimal_places=2, default=100000)  # 阶段目标（如10万）
    stage_current = models.DecimalField(max_digits=12, decimal_places=2, default=0)  # 阶段当前
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def total_progress(self):
        """总进度百分比"""
        if self.user.profile.total_target == 0:
            return 0
        return round((self.current_amount / self.user.profile.total_target) * 100, 2)

    @property
    def stage_progress(self):
        """阶段进度百分比"""
        if self.stage_target == 0:
            return 0
        return round((self.stage_current / self.stage_target) * 100, 2)

    def __str__(self):
        return f"{self.user.username}的储蓄进度"