<template>
  <div class="progress-container">
    <div class="progress-header">
      <div class="target-info">
        <h2 class="target-title">
          <i class="el-icon-coin"></i>
          100万储蓄目标
        </h2>
        <p class="target-subtitle">距离目标还有 {{ formatMoney(1000000 - progress.current_amount) }}</p>
      </div>
      <div class="progress-stats">
        <div class="stat-item">
          <div class="stat-value">{{ formatMoney(progress.current_amount) }}</div>
          <div class="stat-label">已储蓄</div>
        </div>
        <div class="stat-item">
          <div class="stat-value">{{ progress.total_progress }}%</div>
          <div class="stat-label">完成度</div>
        </div>
      </div>
    </div>
    
    <div class="progress-main">
      <div class="progress-circle">
        <el-progress 
          type="circle"
          :percentage="progress.total_progress" 
          :width="120"
          :stroke-width="8"
          :color="progressColor"
          :format="formatProgress"
        ></el-progress>
      </div>
      <div class="progress-details">
        <div class="detail-item">
          <span class="detail-label">阶段目标</span>
          <span class="detail-value">{{ formatMoney(progress.stage_target) }}</span>
        </div>
        <div class="detail-item">
          <span class="detail-label">阶段进度</span>
          <span class="detail-value">{{ progress.stage_progress }}%</span>
        </div>
        <div class="progress-bar-container">
          <el-progress 
            :percentage="progress.stage_progress" 
            stroke-width="6" 
            stroke-linecap="round"
            :color="stageProgressColor"
            :show-text="false"
          ></el-progress>
        </div>
      </div>
    </div>
    
    <div class="progress-actions">
      <el-button type="primary" icon="el-icon-plus" @click="$emit('add-record')">
        添加记录
      </el-button>
      <el-button type="success" icon="el-icon-refresh" @click="fetchProgress">
        刷新数据
      </el-button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import axios from 'axios';
import { ElProgress, ElButton } from 'element-plus';

const progress = ref({
  total_progress: 0,
  current_amount: 0,
  stage_target: 0,
  stage_progress: 0
});

// 计算进度条颜色
const progressColor = computed(() => {
  const p = progress.value.total_progress;
  if (p >= 80) return '#67C23A';
  if (p >= 60) return '#E6A23C';
  if (p >= 40) return '#409EFF';
  return '#F56C6C';
});

// 计算阶段进度条颜色
const stageProgressColor = computed(() => {
  const p = progress.value.stage_progress;
  if (p >= 80) return '#67C23A';
  if (p >= 60) return '#E6A23C';
  if (p >= 40) return '#409EFF';
  return '#F56C6C';
});

// 获取进度数据
const fetchProgress = async () => {
  try {
    const res = await axios.get('/api/target/progress/');
    progress.value = res.data;
  } catch (err) {
    console.error('获取进度失败:', err);
  }
};

// 格式化金额显示
const formatMoney = (amount) => {
  return new Intl.NumberFormat('zh-CN', {
    style: 'currency',
    currency: 'CNY'
  }).format(amount || 0);
};

// 格式化进度显示
const formatProgress = (percentage) => {
  return `${percentage}%`;
};

// 暴露方法给父组件调用
// eslint-disable-next-line no-undef
defineExpose({
  fetchProgress
});

// eslint-disable-next-line no-undef
defineEmits(['add-record']);

onMounted(fetchProgress);
</script>

<style scoped>
.progress-container {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 20px;
  padding: 30px;
  margin: 20px 0;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  color: white;
  position: relative;
  overflow: hidden;
}

.progress-container::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="20" cy="20" r="2" fill="white" opacity="0.1"/><circle cx="80" cy="80" r="2" fill="white" opacity="0.1"/><circle cx="40" cy="70" r="1" fill="white" opacity="0.1"/><circle cx="70" cy="30" r="1" fill="white" opacity="0.1"/></svg>');
  pointer-events: none;
}

.progress-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  position: relative;
  z-index: 1;
}

.target-info {
  flex: 1;
}

.target-title {
  font-size: 28px;
  font-weight: 700;
  margin: 0 0 8px 0;
  display: flex;
  align-items: center;
  gap: 10px;
}

.target-title i {
  font-size: 32px;
  color: #FFD700;
}

.target-subtitle {
  font-size: 16px;
  opacity: 0.9;
  margin: 0;
}

.progress-stats {
  display: flex;
  gap: 30px;
}

.stat-item {
  text-align: center;
}

.stat-value {
  font-size: 24px;
  font-weight: 700;
  color: #FFD700;
  margin-bottom: 4px;
}

.stat-label {
  font-size: 14px;
  opacity: 0.8;
}

.progress-main {
  display: flex;
  align-items: center;
  gap: 40px;
  margin-bottom: 30px;
  position: relative;
  z-index: 1;
}

.progress-circle {
  flex-shrink: 0;
}

.progress-details {
  flex: 1;
}

.detail-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
  padding: 10px 0;
}

.detail-label {
  font-size: 16px;
  opacity: 0.9;
}

.detail-value {
  font-size: 18px;
  font-weight: 600;
  color: #FFD700;
}

.progress-bar-container {
  margin-top: 20px;
  padding: 0 10px;
}

.progress-actions {
  display: flex;
  gap: 15px;
  justify-content: center;
  position: relative;
  z-index: 1;
}

.progress-actions .el-button {
  border-radius: 25px;
  padding: 12px 24px;
  font-weight: 600;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
  transition: all 0.3s ease;
}

.progress-actions .el-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);
}

/* 响应式设计 */
@media (max-width: 768px) {
  .progress-header {
    flex-direction: column;
    gap: 20px;
    text-align: center;
  }
  
  .progress-stats {
    justify-content: center;
  }
  
  .progress-main {
    flex-direction: column;
    gap: 20px;
    text-align: center;
  }
  
  .progress-actions {
    flex-direction: column;
    align-items: center;
  }
}
</style>