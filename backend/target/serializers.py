from rest_framework import serializers
from .models import SavingsProgress

class SavingsProgressSerializer(serializers.ModelSerializer):
    total_progress = serializers.FloatField(read_only=True)
    stage_progress = serializers.FloatField(read_only=True)
    stage_remaining = serializers.SerializerMethodField()

    class Meta:
        model = SavingsProgress
        fields = ['current_amount', 'total_progress', 'stage_target', 
                  'stage_current', 'stage_progress', 'stage_remaining']

    def get_stage_remaining(self, obj):
        """计算阶段剩余金额"""
        return round(obj.stage_target - obj.stage_current, 2)