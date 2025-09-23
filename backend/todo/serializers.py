from rest_framework import serializers
from .models import TodoItem

class TodoItemSerializer(serializers.ModelSerializer):
    """
    代办事项序列化器：
    - 序列化化/反序列化代办数据
    - 自动验证必填字段
    - 控制只读字段（如创建时间）
    """
    class Meta:
        model = TodoItem
        # 定义需要序列化/反序列化的字段
        fields = [
            'id', 'title', 'content', 'item_type',
            'is_completed', 'created_at', 'completed_at'
        ]
        # 只读字段（由系统自动生成，不允许前端修改）
        read_only_fields = ['id', 'created_at', 'completed_at']
    
    def validate_title(self, value):
        """验证代办标题长度"""
        if len(value.strip()) == 0:
            raise serializers.ValidationError("代办标题不能为空")
        if len(value) > 100:
            raise serializers.ValidationError("标题长度不能超过100个字符")
        return value
    
    def validate_item_type(self, value):
        """验证代办类型是否合法"""
        valid_types = dict(TodoItem.TYPE_CHOICES).keys()
        if value not in valid_types:
            raise serializers.ValidationError(f"无效的类型，可选值：{', '.join(valid_types)}")
        return value
    