<!-- eslint-disable-next-line vue/multi-word-component-names -->
<template>
  <div class="home-container">
    <!-- 顶部醒目的100万进度条 -->
    <ProgressHeader ref="progressHeader" />
    
    <!-- 主要内容区域 -->
    <div class="main-content">
      <div class="content-wrapper">
        <!-- 模块切换标签页 -->
        <ModuleTabs ref="moduleTabs" @record-created="refreshProgress" />
      </div>
    </div>
  </div>
</template>

<script setup>
import ProgressHeader from '../components/ProgressHeader.vue';
import ModuleTabs from '../components/ModuleTabs.vue';
import { ref } from 'vue';

const progressHeader = ref(null);
const moduleTabs = ref(null);

// 刷新进度数据
const refreshProgress = () => {
  if (progressHeader.value) {
    progressHeader.value.fetchProgress();
  }
};

// 切换到指定模块
const switchToModule = (moduleId) => {
  if (moduleTabs.value) {
    moduleTabs.value.switchTab(moduleId);
  }
};
</script>

<style scoped>
.home-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}

.main-content {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.content-wrapper {
  width: 100%;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .main-content {
    padding: 15px;
  }
}

@media (max-width: 480px) {
  .main-content {
    padding: 10px;
  }
}
</style>