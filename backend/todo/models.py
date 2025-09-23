from django.db import models
from django.contrib.auth.models import User

class TodoItem(models.Model):
    """代办事项"""
    TYPE_CHOICES = [
        ('财务', '财务相关'),
        ('理财', '理财操作'),
        ('学习', '知识学习'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='todo_items')
    title = models.CharField(max_length=100)
    content = models.TextField(blank=True, null=True)
    item_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ['is_completed', '-created_at']

    def __str__(self):
        return f"{self.user.username}的代办: {self.title}"