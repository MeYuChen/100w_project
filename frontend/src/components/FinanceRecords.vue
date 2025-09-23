<template>
  <div class="finance-records-container">
    <div class="records-header">
      <h3 class="records-title">
        <i class="el-icon-list"></i>
        收支记录
      </h3>
      <p class="records-subtitle">查看您的所有收支记录</p>
    </div>
    
    <el-card class="records-card" shadow="hover">
      <div class="records-summary">
        <div class="summary-item income">
          <div class="summary-icon">
            <i class="el-icon-top"></i>
          </div>
          <div class="summary-content">
            <div class="summary-label">总收入</div>
            <div class="summary-value">{{ formatMoney(totalIncome) }}</div>
          </div>
        </div>
        
        <div class="summary-item expense">
          <div class="summary-icon">
            <i class="el-icon-bottom"></i>
          </div>
          <div class="summary-content">
            <div class="summary-label">总支出</div>
            <div class="summary-value">{{ formatMoney(totalExpense) }}</div>
          </div>
        </div>
        
        <div class="summary-item balance">
          <div class="summary-icon">
            <i class="el-icon-coin"></i>
          </div>
          <div class="summary-content">
            <div class="summary-label">净收入</div>
            <div class="summary-value" :class="{ positive: netIncome >= 0, negative: netIncome < 0 }">
              {{ formatMoney(netIncome) }}
            </div>
          </div>
        </div>
      </div>
      
      <div class="records-list" v-loading="loading">
        <div v-if="records.length === 0" class="empty-state">
          <i class="el-icon-document"></i>
          <p>暂无收支记录</p>
          <p class="empty-hint">添加您的第一笔记录开始管理财务吧！</p>
        </div>
        
        <div v-else class="records-grid">
          <div 
            v-for="record in records" 
            :key="record.id"
            class="record-item"
            :class="{ income: record.amount > 0, expense: record.amount < 0 }"
          >
            <div class="record-icon">
              <i :class="record.amount > 0 ? 'el-icon-top' : 'el-icon-bottom'"></i>
            </div>
            <div class="record-content">
              <div class="record-amount">{{ formatMoney(record.amount) }}</div>
              <div class="record-category">{{ record.category }}</div>
              <div class="record-time">{{ formatTime(record.create_time) }}</div>
              <div v-if="record.remark" class="record-remark">{{ record.remark }}</div>
            </div>
            <div class="record-actions">
              <el-button 
                type="danger" 
                size="small" 
                icon="el-icon-delete"
                @click="deleteRecord(record.id)"
                circle
              ></el-button>
            </div>
          </div>
        </div>
      </div>
      
      <div class="records-pagination" v-if="records.length > 0">
        <el-pagination
          v-model:current-page="currentPage"
          :page-size="pageSize"
          :total="totalRecords"
          layout="prev, pager, next, total"
          @current-change="handlePageChange"
        ></el-pagination>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import axios from 'axios';
import { ElCard, ElButton, ElPagination, ElMessage, ElMessageBox } from 'element-plus';

const records = ref([]);
const loading = ref(false);
const currentPage = ref(1);
const pageSize = ref(10);
const totalRecords = ref(0);

// 计算总收入和总支出
const totalIncome = computed(() => {
  return records.value
    .filter(record => record.amount > 0)
    .reduce((sum, record) => sum + parseFloat(record.amount), 0);
});

const totalExpense = computed(() => {
  return Math.abs(records.value
    .filter(record => record.amount < 0)
    .reduce((sum, record) => sum + parseFloat(record.amount), 0));
});

const netIncome = computed(() => {
  return totalIncome.value - totalExpense.value;
});

// 获取记录列表
const fetchRecords = async () => {
  loading.value = true;
  try {
    const response = await axios.get('/api/finance/records/', {
      params: {
        page: currentPage.value,
        page_size: pageSize.value
      }
    });
    
    if (response.data.results) {
      records.value = response.data.results;
      totalRecords.value = response.data.count || response.data.results.length;
    } else {
      records.value = response.data;
      totalRecords.value = response.data.length;
    }
  } catch (error) {
    console.error('获取记录失败:', error);
    ElMessage.error('获取记录失败');
  } finally {
    loading.value = false;
  }
};

// 删除记录
const deleteRecord = async (recordId) => {
  try {
    await ElMessageBox.confirm(
      '确定要删除这条记录吗？',
      '确认删除',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning',
      }
    );
    
    await axios.delete(`/api/finance/records/${recordId}/`);
    ElMessage.success('删除成功');
    await fetchRecords();
  } catch (error) {
    if (error !== 'cancel') {
      console.error('删除失败:', error);
      ElMessage.error('删除失败');
    }
  }
};

// 处理分页变化
const handlePageChange = (page) => {
  currentPage.value = page;
  fetchRecords();
};

// 格式化金额
const formatMoney = (amount) => {
  return new Intl.NumberFormat('zh-CN', {
    style: 'currency',
    currency: 'CNY'
  }).format(amount || 0);
};

// 格式化时间
const formatTime = (timeString) => {
  const date = new Date(timeString);
  return date.toLocaleString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  });
};

// 暴露刷新方法
defineExpose({
  fetchRecords
});

onMounted(fetchRecords);
</script>

<style scoped>
.finance-records-container {
  margin: 20px 0;
}

.records-header {
  text-align: center;
  margin-bottom: 30px;
}

.records-title {
  font-size: 24px;
  font-weight: 700;
  color: #303133;
  margin: 0 0 8px 0;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
}

.records-title i {
  font-size: 28px;
  color: #409EFF;
}

.records-subtitle {
  color: #909399;
  font-size: 14px;
  margin: 0;
}

.records-card {
  border-radius: 16px;
  border: none;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
}

.records-card:hover {
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
  transform: translateY(-2px);
}

.records-summary {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
  padding-bottom: 20px;
  border-bottom: 1px solid #EBEEF5;
}

.summary-item {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 20px;
  border-radius: 12px;
  background: #f8f9fa;
  transition: all 0.3s ease;
}

.summary-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.summary-item.income {
  background: linear-gradient(135deg, #67C23A, #85CE61);
  color: white;
}

.summary-item.expense {
  background: linear-gradient(135deg, #F56C6C, #F78989);
  color: white;
}

.summary-item.balance {
  background: linear-gradient(135deg, #409EFF, #66B1FF);
  color: white;
}

.summary-icon {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
}

.summary-content {
  flex: 1;
}

.summary-label {
  font-size: 14px;
  opacity: 0.9;
  margin-bottom: 5px;
}

.summary-value {
  font-size: 20px;
  font-weight: 700;
}

.summary-value.positive {
  color: #67C23A;
}

.summary-value.negative {
  color: #F56C6C;
}

.records-list {
  min-height: 200px;
}

.empty-state {
  text-align: center;
  padding: 60px 20px;
  color: #909399;
}

.empty-state i {
  font-size: 64px;
  margin-bottom: 20px;
  opacity: 0.5;
}

.empty-state p {
  font-size: 16px;
  margin: 0 0 10px 0;
}

.empty-hint {
  font-size: 14px !important;
  opacity: 0.7;
}

.records-grid {
  display: grid;
  gap: 15px;
}

.record-item {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 20px;
  border-radius: 12px;
  background: #f8f9fa;
  border-left: 4px solid #DCDFE6;
  transition: all 0.3s ease;
}

.record-item:hover {
  transform: translateX(5px);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.record-item.income {
  border-left-color: #67C23A;
}

.record-item.expense {
  border-left-color: #F56C6C;
}

.record-icon {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  color: white;
}

.record-item.income .record-icon {
  background: #67C23A;
}

.record-item.expense .record-icon {
  background: #F56C6C;
}

.record-content {
  flex: 1;
}

.record-amount {
  font-size: 18px;
  font-weight: 700;
  margin-bottom: 5px;
}

.record-item.income .record-amount {
  color: #67C23A;
}

.record-item.expense .record-amount {
  color: #F56C6C;
}

.record-category {
  font-size: 14px;
  color: #606266;
  margin-bottom: 5px;
}

.record-time {
  font-size: 12px;
  color: #909399;
  margin-bottom: 5px;
}

.record-remark {
  font-size: 13px;
  color: #909399;
  font-style: italic;
}

.record-actions {
  opacity: 0;
  transition: opacity 0.3s ease;
}

.record-item:hover .record-actions {
  opacity: 1;
}

.records-pagination {
  display: flex;
  justify-content: center;
  margin-top: 30px;
  padding-top: 20px;
  border-top: 1px solid #EBEEF5;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .records-summary {
    grid-template-columns: 1fr;
  }
  
  .record-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
  
  .record-actions {
    opacity: 1;
    align-self: flex-end;
  }
}
</style>
