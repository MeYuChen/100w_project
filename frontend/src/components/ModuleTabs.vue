<template>
  <div class="module-tabs">
    <div class="tabs-container">
      <div class="tabs-nav">
        <button
          v-for="tab in tabs"
          :key="tab.id"
          :class="['tab-button', { active: activeTab === tab.id }]"
          @click="switchTab(tab.id)"
        >
          <i :class="tab.icon"></i>
          <span class="tab-text">{{ tab.name }}</span>
          <div v-if="tab.badge" class="tab-badge">{{ tab.badge }}</div>
        </button>
      </div>
      
      <div class="tabs-content">
        <transition name="tab-fade" mode="out-in">
          <component 
            :is="currentTabComponent" 
            :key="activeTab"
            @record-created="handleRecordCreated"
            @add-record="handleAddRecord"
          />
        </transition>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import FinanceForm from './FinanceForm.vue';
import FinanceRecords from './FinanceRecords.vue';
import ProgressBar from './ProgressBar.vue';
import TodoManager from './TodoManager.vue';
import UserManager from './UserManager.vue';

const activeTab = ref('finance-form');

const tabs = ref([
  {
    id: 'finance-form',
    name: '收支记录',
    icon: 'el-icon-edit-outline',
    component: FinanceForm,
    badge: null
  },
  {
    id: 'finance-records',
    name: '记录查询',
    icon: 'el-icon-tickets',
    component: FinanceRecords,
    badge: null
  },
  {
    id: 'progress-track',
    name: '进度跟踪',
    icon: 'el-icon-pie-chart',
    component: ProgressBar,
    badge: null
  },
  {
    id: 'todo-management',
    name: '待办管理',
    icon: 'el-icon-list',
    component: TodoManager,
    badge: null
  },
  {
    id: 'user-management',
    name: '用户管理',
    icon: 'el-icon-user',
    component: UserManager,
    badge: null
  }
]);

const currentTabComponent = computed(() => {
  const tab = tabs.value.find(t => t.id === activeTab.value);
  return tab ? tab.component : FinanceForm;
});

const switchTab = (tabId) => {
  activeTab.value = tabId;
};

// 处理记录创建事件
const handleRecordCreated = () => {
  // 触发父组件的进度刷新
  emit('record-created');
};

// 处理添加记录事件
const handleAddRecord = () => {
  // 切换到收支记录标签
  switchTab('finance-form');
};

// 定义emit
const emit = defineEmits(['record-created']);

// 暴露方法给父组件调用
defineExpose({
  switchTab,
  activeTab
});
</script>

<style scoped>
.module-tabs {
  background: white;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  overflow: hidden;
  margin: 20px 0;
}

.tabs-container {
  width: 100%;
}

.tabs-nav {
  display: flex;
  background: #f8f9fa;
  border-bottom: 1px solid #e9ecef;
  overflow-x: auto;
  scrollbar-width: none;
  -ms-overflow-style: none;
}

.tabs-nav::-webkit-scrollbar {
  display: none;
}

.tab-button {
  position: relative;
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 16px 15px;
  background: transparent;
  border: none;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  color: #6c757d;
  transition: all 0.3s ease;
  white-space: nowrap;
  min-width: 100px;
  justify-content: center;
}

.tab-button:hover {
  background: rgba(64, 158, 255, 0.05);
  color: #409EFF;
}

.tab-button.active {
  background: white;
  color: #409EFF;
  font-weight: 600;
}

.tab-button.active::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, #409EFF 0%, #667eea 100%);
  border-radius: 3px 3px 0 0;
}

.tab-button i {
  font-size: 16px;
}

.tab-text {
  font-size: 14px;
}

.tab-badge {
  position: absolute;
  top: 8px;
  right: 8px;
  background: #ff4757;
  color: white;
  font-size: 10px;
  font-weight: 600;
  padding: 2px 6px;
  border-radius: 10px;
  line-height: 1;
  min-width: 18px;
  text-align: center;
}

.tabs-content {
  min-height: 400px;
  padding: 0;
}

/* 标签切换动画 */
.tab-fade-enter-active,
.tab-fade-leave-active {
  transition: all 0.3s ease;
}

.tab-fade-enter-from {
  opacity: 0;
  transform: translateX(20px);
}

.tab-fade-leave-to {
  opacity: 0;
  transform: translateX(-20px);
}

/* 响应式设计 */
@media (max-width: 768px) {
  .tab-button {
    padding: 12px 16px;
    min-width: 100px;
    font-size: 13px;
  }
  
  .tab-button i {
    font-size: 14px;
  }
  
  .tab-text {
    font-size: 13px;
  }
  
  .tabs-content {
    min-height: 300px;
  }
}

@media (max-width: 480px) {
  .tab-button {
    padding: 10px 12px;
    min-width: 80px;
    gap: 4px;
  }
  
  .tab-button i {
    font-size: 12px;
  }
  
  .tab-text {
    font-size: 12px;
  }
  
  .tab-badge {
    font-size: 8px;
    padding: 1px 4px;
    min-width: 14px;
  }
}

/* 深色模式支持 */
@media (prefers-color-scheme: dark) {
  .module-tabs {
    background: #1a1a1a;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  }
  
  .tabs-nav {
    background: #2d2d2d;
    border-bottom-color: #404040;
  }
  
  .tab-button {
    color: #b0b0b0;
  }
  
  .tab-button:hover {
    background: rgba(64, 158, 255, 0.1);
    color: #409EFF;
  }
  
  .tab-button.active {
    background: #1a1a1a;
    color: #409EFF;
  }
}
</style>
