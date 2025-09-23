from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models import F

class FinanceRecord(models.Model):
    """收支记录"""
    CATEGORY_CHOICES = [
        ('必要刚性', '必要刚性支出'),
        ('必要弹性', '必要弹性支出'),
        ('非必要', '非必要支出'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='finance_records')
    amount = models.DecimalField(max_digits=10, decimal_places=2)  # 正数收入，负数支出
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    is_income = models.BooleanField()  # 是否为收入
    create_time = models.DateTimeField()  # 交易时间
    remark = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-create_time']
        indexes = [
            models.Index(fields=['user', 'create_time']),  # 优化时间范围查询
        ]

    def __str__(self):
        return f"{self.user.username}的{'收入' if self.is_income else '支出'}: {self.amount}"

# 信号：收支记录创建后更新进度
@receiver(post_save, sender=FinanceRecord)
def update_savings_progress(sender, instance, created, **kwargs):
    if created:
        # 延迟导入避免循环导入
        from target.models import SavingsProgress
        progress, _ = SavingsProgress.objects.get_or_create(user=instance.user)
        # 更新总金额和阶段金额
        progress.current_amount = F('current_amount') + instance.amount
        progress.stage_current = F('stage_current') + instance.amount
        progress.save()
        # 刷新F()表达式计算后的值
        progress.refresh_from_db()