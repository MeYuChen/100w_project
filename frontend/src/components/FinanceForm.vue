<template>
  <div class="finance-form-container">
    <div class="form-header">
      <h3 class="form-title">
        <i class="el-icon-edit-outline"></i>
        收支记录
      </h3>
      <p class="form-subtitle">记录您的每一笔收入和支出</p>
    </div>
    
    <el-card class="form-card" shadow="hover">
      <el-form 
        ref="formRef" 
        :model="form" 
        :rules="rules"
        label-width="100px" 
        @submit.prevent="handleSubmit"
        class="finance-form"
      >
        <div class="form-row">
          <el-form-item label="金额" prop="amount" class="amount-item">
            <el-input 
              v-model="form.amount" 
              type="number" 
              placeholder="收入为正，支出为负"
              size="large"
              class="amount-input"
              @input="updateAmountType"
            >
              <template #prefix>
                <i :class="amountIcon" :style="{ color: amountColor }"></i>
              </template>
            </el-input>
            <div class="amount-hint" :style="{ color: amountColor }">
              {{ amountHint }}
            </div>
          </el-form-item>
        </div>
        
        <div class="form-row">
          <el-form-item label="分类" prop="category">
            <el-select 
              v-model="form.category" 
              placeholder="选择分类"
              size="large"
              class="category-select"
            >
              <el-option label="必要刚性支出" value="必要刚性">
                <span class="option-content">
                  <i class="el-icon-warning"></i>
                  <span>必要刚性支出</span>
                  <small>房租、水电费等</small>
                </span>
              </el-option>
              <el-option label="必要弹性支出" value="必要弹性">
                <span class="option-content">
                  <i class="el-icon-info"></i>
                  <span>必要弹性支出</span>
                  <small>餐饮、交通等</small>
                </span>
              </el-option>
              <el-option label="非必要支出" value="非必要">
                <span class="option-content">
                  <i class="el-icon-star-off"></i>
                  <span>非必要支出</span>
                  <small>娱乐、购物等</small>
                </span>
              </el-option>
            </el-select>
          </el-form-item>
        </div>
        
        <div class="form-row">
          <el-form-item label="交易时间" prop="create_time">
            <el-date-picker 
              v-model="form.create_time" 
              type="datetime" 
              placeholder="选择时间"
              size="large"
              format="YYYY-MM-DD HH:mm"
              value-format="YYYY-MM-DD HH:mm:ss"
              class="datetime-picker"
            ></el-date-picker>
          </el-form-item>
        </div>
        
        <div class="form-row">
          <el-form-item label="备注">
            <el-input 
              v-model="form.remark" 
              type="textarea" 
              placeholder="添加备注信息（可选）"
              :rows="3"
              maxlength="200"
              show-word-limit
              class="remark-textarea"
            ></el-input>
          </el-form-item>
        </div>
        
        <div class="form-actions">
          <el-button 
            type="primary" 
            native-type="submit"
            size="large"
            :loading="submitting"
            class="submit-btn"
          >
            <i class="el-icon-check"></i>
            {{ submitting ? '提交中...' : '提交记录' }}
          </el-button>
          <el-button 
            type="default" 
            size="large"
            @click="resetForm"
            class="reset-btn"
          >
            <i class="el-icon-refresh"></i>
            重置
          </el-button>
        </div>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import axios from 'axios';
import { ElCard, ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElDatePicker, ElButton, ElMessage } from 'element-plus';

const formRef = ref(null);
const submitting = ref(false);
const form = ref({
  amount: null,
  category: '',
  create_time: new Date(),
  remark: ''
});

// 表单验证规则
const rules = {
  amount: [
    { required: true, message: '请输入金额', trigger: 'blur' },
    { type: 'number', message: '金额必须为数字', trigger: 'blur' }
  ],
  category: [
    { required: true, message: '请选择分类', trigger: 'change' }
  ],
  create_time: [
    { required: true, message: '请选择交易时间', trigger: 'change' }
  ]
};

// 计算金额类型相关属性
const amountType = computed(() => {
  const amount = parseFloat(form.value.amount);
  if (!amount) return 'neutral';
  return amount > 0 ? 'income' : 'expense';
});

const amountIcon = computed(() => {
  switch (amountType.value) {
    case 'income': return 'el-icon-top';
    case 'expense': return 'el-icon-bottom';
    default: return 'el-icon-minus';
  }
});

const amountColor = computed(() => {
  switch (amountType.value) {
    case 'income': return '#67C23A';
    case 'expense': return '#F56C6C';
    default: return '#909399';
  }
});

const amountHint = computed(() => {
  switch (amountType.value) {
    case 'income': return '这是一笔收入';
    case 'expense': return '这是一笔支出';
    default: return '请输入金额';
  }
});

// 更新金额类型
const updateAmountType = () => {
  // 触发响应式更新
};

const handleSubmit = async () => {
  if (!formRef.value) return;
  
  try {
    const valid = await formRef.value.validate();
    if (!valid) return;
    
    submitting.value = true;
    
    // 自动判断收入/支出
    const isIncome = form.value.amount > 0;
    const payload = {
      amount: parseFloat(form.value.amount),
      category: form.value.category,
      create_time: form.value.create_time.toISOString(),
      remark: form.value.remark,
      is_income: isIncome
    };
    
    await axios.post('/api/finance/records/', payload);
    
    ElMessage.success('记录添加成功！');
    
    // 提交成功后重置表单
    resetForm();
    
    // 触发父组件刷新
    emit('record-created');
  } catch (err) {
    console.error('提交失败:', err);
    ElMessage.error('提交失败，请重试');
  } finally {
    submitting.value = false;
  }
};

const resetForm = () => {
  if (formRef.value) {
    formRef.value.resetFields();
  }
  form.value = {
    amount: null,
    category: '',
    create_time: new Date(),
    remark: ''
  };
};

// eslint-disable-next-line no-undef
const emit = defineEmits(['record-created']);
</script>

<style scoped>
.finance-form-container {
  margin: 20px 0;
}

.form-header {
  text-align: center;
  margin-bottom: 30px;
}

.form-title {
  font-size: 24px;
  font-weight: 700;
  color: #303133;
  margin: 0 0 8px 0;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
}

.form-title i {
  font-size: 28px;
  color: #409EFF;
}

.form-subtitle {
  color: #909399;
  font-size: 14px;
  margin: 0;
}

.form-card {
  border-radius: 16px;
  border: none;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
}

.form-card:hover {
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
  transform: translateY(-2px);
}

.finance-form {
  padding: 20px;
}

.form-row {
  margin-bottom: 24px;
}

.amount-item {
  position: relative;
}

.amount-input {
  font-size: 18px;
  font-weight: 600;
}

.amount-hint {
  position: absolute;
  bottom: -20px;
  left: 0;
  font-size: 12px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.category-select {
  width: 100%;
}

.option-content {
  display: flex;
  align-items: center;
  gap: 8px;
}

.option-content i {
  font-size: 16px;
  color: #409EFF;
}

.option-content span {
  font-weight: 500;
}

.option-content small {
  margin-left: auto;
  color: #909399;
  font-size: 12px;
}

.datetime-picker {
  width: 100%;
}

.remark-textarea {
  resize: none;
}

.form-actions {
  display: flex;
  gap: 15px;
  justify-content: center;
  margin-top: 30px;
  padding-top: 20px;
  border-top: 1px solid #EBEEF5;
}

.submit-btn, .reset-btn {
  border-radius: 25px;
  padding: 12px 30px;
  font-weight: 600;
  font-size: 16px;
  min-width: 140px;
  transition: all 0.3s ease;
}

.submit-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
}

.submit-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
}

.reset-btn {
  background: #F5F7FA;
  border: 1px solid #DCDFE6;
  color: #606266;
}

.reset-btn:hover {
  background: #ECF5FF;
  border-color: #B3D8FF;
  color: #409EFF;
  transform: translateY(-2px);
}

/* 表单项动画 */
.form-row {
  animation: fadeInUp 0.6s ease-out;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 响应式设计 */
@media (max-width: 768px) {
  .form-actions {
    flex-direction: column;
    align-items: center;
  }
  
  .submit-btn, .reset-btn {
    width: 100%;
    max-width: 200px;
  }
  
  .finance-form {
    padding: 15px;
  }
  
  .form-row {
    margin-bottom: 20px;
  }
}

/* Element Plus 组件样式覆盖 */
:deep(.el-form-item__label) {
  font-weight: 600;
  color: #303133;
}

:deep(.el-input__inner) {
  border-radius: 8px;
  border: 2px solid #EBEEF5;
  transition: all 0.3s ease;
}

:deep(.el-input__inner:focus) {
  border-color: #409EFF;
  box-shadow: 0 0 0 2px rgba(64, 158, 255, 0.1);
}

:deep(.el-select .el-input__inner) {
  border-radius: 8px;
}

:deep(.el-textarea__inner) {
  border-radius: 8px;
  border: 2px solid #EBEEF5;
  transition: all 0.3s ease;
}

:deep(.el-textarea__inner:focus) {
  border-color: #409EFF;
  box-shadow: 0 0 0 2px rgba(64, 158, 255, 0.1);
}
</style>