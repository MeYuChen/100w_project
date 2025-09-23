from rest_framework import serializers
from .models import FinanceRecord

class FinanceRecordSerializer(serializers.ModelSerializer):
    """
    收支记录序列化器：
    - 处理收支数据的序列化/反序列化
    - 验证金额、分类等关键字段
    - 自动关联当前用户（创建时）
    """
    class Meta:
        model = FinanceRecord
        # 定义需要序列化/反序列化的字段
        fields = [
            'id', 'amount', 'category', 'is_income',
            'create_time', 'remark', 'created_at'
        ]
        # 只读字段（系统自动生成）
        read_only_fields = ['id', 'created_at']
    
    def validate_amount(self, value):
        """验证金额合法性"""
        if value == 0:
            raise serializers.ValidationError("金额不能为0")
        # 支出金额应为负数（前端也可处理，但后端做二次验证）
        is_income = self.initial_data.get('is_income', False)
        if is_income and value < 0:
            raise serializers.ValidationError("收入金额不能为负数")
        if not is_income and value > 0:
            raise serializers.ValidationError("支出金额不能为正数")
        return value
    
    def validate_category(self, value):
        """验证支出分类是否合法"""
        valid_categories = dict(FinanceRecord.CATEGORY_CHOICES).keys()
        if value not in valid_categories:
            raise serializers.ValidationError(f"无效的分类，可选值：{', '.join(valid_categories)}")
        return value
    
    def create(self, validated_data):
        """创建时自动关联当前用户（从请求上下文获取）"""
        # 用户已经在视图中处理过了，直接创建
        return super().create(validated_data)
    