<template>
  <div class="progress-header">
    <div class="progress-header-bg">
      <div class="progress-header-content">
        <div class="progress-title-section">
          <h1 class="progress-title">
            <i class="el-icon-coin"></i>
            100万储蓄目标
          </h1>
          <p class="progress-subtitle">让每一分钱都有价值，让梦想成为现实</p>
        </div>
        
        <div class="progress-stats-grid">
          <div class="stat-card">
            <div class="stat-icon">
              <i class="el-icon-coin"></i>
            </div>
            <div class="stat-content">
              <div class="stat-value">{{ formatMoney(progress.current_amount) }}</div>
              <div class="stat-label">已储蓄</div>
            </div>
          </div>
          
          <div class="stat-card">
            <div class="stat-icon">
              <i class="el-icon-pie-chart"></i>
            </div>
            <div class="stat-content">
              <div class="stat-value">{{ progress.total_progress || 0 }}%</div>
              <div class="stat-label">完成度</div>
            </div>
          </div>
          
          <div class="stat-card">
            <div class="stat-icon">
              <i class="el-icon-time"></i>
            </div>
            <div class="stat-content">
              <div class="stat-value">{{ formatMoney(1000000 - progress.current_amount) }}</div>
              <div class="stat-label">剩余目标</div>
            </div>
          </div>
        </div>
      </div>
      
      <!-- 长条进度条 -->
      <div class="progress-bar-container">
        <div class="progress-bar-bg">
          <div 
            class="progress-bar-fill"
            :style="{ width: (progress.total_progress || 0) + '%' }"
          ></div>
        </div>
        <div class="progress-bar-label">
          <span class="progress-text">{{ progress.total_progress || 0 }}%</span>
          <span class="progress-target">目标: 100万</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const progress = ref({
  current_amount: 0,
  total_progress: 0,
  stage_target: 0,
  stage_current: 0,
  stage_progress: 0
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

// 暴露方法给父组件调用
defineExpose({
  fetchProgress
});

onMounted(fetchProgress);
</script>

<style scoped>
.progress-header {
  position: relative;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  overflow: hidden;
}

.progress-header::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="20" cy="20" r="2" fill="white" opacity="0.1"/><circle cx="80" cy="80" r="2" fill="white" opacity="0.1"/><circle cx="40" cy="70" r="1" fill="white" opacity="0.1"/><circle cx="70" cy="30" r="1" fill="white" opacity="0.1"/></svg>');
  pointer-events: none;
}

.progress-header-bg {
  position: relative;
  z-index: 1;
  padding: 40px 20px 30px;
}

.progress-header-content {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.progress-title-section {
  flex: 1;
}

.progress-title {
  font-size: 2.5rem;
  font-weight: 800;
  margin: 0 0 10px 0;
  display: flex;
  align-items: center;
  gap: 15px;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.progress-title i {
  font-size: 3rem;
  color: #FFD700;
  animation: pulse 2s infinite;
}

.progress-subtitle {
  font-size: 1.1rem;
  opacity: 0.9;
  margin: 0;
  font-weight: 300;
}

.progress-stats-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 30px;
  min-width: 500px;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 20px;
  background: rgba(255, 255, 255, 0.15);
  border-radius: 16px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  transition: all 0.3s ease;
}

.stat-card:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: translateY(-2px);
}

.stat-icon {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  color: #FFD700;
}

.stat-content {
  flex: 1;
}

.stat-value {
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 4px;
  color: #FFD700;
}

.stat-label {
  font-size: 0.9rem;
  opacity: 0.8;
  font-weight: 500;
}

.progress-bar-container {
  max-width: 1200px;
  margin: 0 auto;
}

.progress-bar-bg {
  width: 100%;
  height: 20px;
  background: rgba(255, 255, 255, 0.2);
  border-radius: 10px;
  overflow: hidden;
  position: relative;
  margin-bottom: 10px;
}

.progress-bar-fill {
  height: 100%;
  background: linear-gradient(90deg, #FFD700 0%, #FFA500 100%);
  border-radius: 10px;
  transition: width 0.8s ease;
  position: relative;
  overflow: hidden;
}

.progress-bar-fill::after {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.4), transparent);
  animation: shimmer 2s infinite;
}

.progress-bar-label {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.9rem;
  font-weight: 600;
}

.progress-text {
  color: #FFD700;
  font-size: 1.1rem;
}

.progress-target {
  opacity: 0.8;
}

/* 动画 */
@keyframes pulse {
  0%, 100% {
    transform: scale(1);
  }
  50% {
    transform: scale(1.1);
  }
}

@keyframes shimmer {
  0% {
    left: -100%;
  }
  100% {
    left: 100%;
  }
}

/* 响应式设计 */
@media (max-width: 1024px) {
  .progress-header-content {
    flex-direction: column;
    gap: 30px;
    text-align: center;
  }
  
  .progress-stats-grid {
    min-width: auto;
    width: 100%;
  }
  
  .progress-title {
    font-size: 2rem;
    justify-content: center;
  }
}

@media (max-width: 768px) {
  .progress-header-bg {
    padding: 30px 15px 20px;
  }
  
  .progress-title {
    font-size: 1.8rem;
    flex-direction: column;
    gap: 10px;
  }
  
  .progress-title i {
    font-size: 2.5rem;
  }
  
  .progress-stats-grid {
    grid-template-columns: 1fr;
    gap: 15px;
  }
  
  .stat-card {
    padding: 15px;
  }
  
  .stat-value {
    font-size: 1.3rem;
  }
}

@media (max-width: 480px) {
  .progress-bar-bg {
    height: 16px;
  }
  
  .progress-bar-label {
    font-size: 0.8rem;
  }
  
  .progress-text {
    font-size: 1rem;
  }
}
</style>
