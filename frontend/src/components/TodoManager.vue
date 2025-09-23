<template>
  <div class="todo-manager-container">
    <div class="todo-header">
      <h3 class="todo-title">
        <i class="el-icon-list"></i>
        待办事项管理
      </h3>
      <p class="todo-subtitle">管理您的储蓄相关任务和目标</p>
    </div>

    <div class="todo-stats">
      <div class="stat-card">
        <div class="stat-icon">
          <i class="el-icon-document"></i>
        </div>
        <div class="stat-content">
          <div class="stat-value">{{ totalTodos }}</div>
          <div class="stat-label">总任务</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon completed">
          <i class="el-icon-check"></i>
        </div>
        <div class="stat-content">
          <div class="stat-value">{{ completedTodos }}</div>
          <div class="stat-label">已完成</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon pending">
          <i class="el-icon-time"></i>
        </div>
        <div class="stat-content">
          <div class="stat-value">{{ pendingTodos }}</div>
          <div class="stat-label">待完成</div>
        </div>
      </div>
    </div>

    <el-card class="todo-card" shadow="hover">
      <div class="todo-actions">
        <el-button type="primary" icon="el-icon-plus" @click="showAddDialog">
          添加任务
        </el-button>
        <el-button type="success" icon="el-icon-refresh" @click="fetchTodos">
          刷新
        </el-button>
      </div>

      <div v-if="todos.length > 0" class="todo-list">
        <div
          v-for="todo in todos"
          :key="todo.id"
          :class="['todo-item', { completed: todo.is_completed }]"
        >
          <div class="todo-content">
            <div class="todo-checkbox">
              <el-checkbox
                v-model="todo.is_completed"
                @change="toggleTodo(todo)"
              ></el-checkbox>
            </div>
            <div class="todo-info">
              <h4 class="todo-item-title">{{ todo.title }}</h4>
              <p v-if="todo.description" class="todo-description">{{ todo.description }}</p>
              <div class="todo-meta">
                <span class="todo-date">
                  <i class="el-icon-time"></i>
                  {{ formatDate(todo.created_at) }}
                </span>
                <el-tag
                  :type="todo.is_completed ? 'success' : 'warning'"
                  size="small"
                >
                  {{ todo.is_completed ? '已完成' : '进行中' }}
                </el-tag>
              </div>
            </div>
          </div>
          <div class="todo-actions-item">
            <el-button
              type="danger"
              icon="el-icon-delete"
              size="small"
              circle
              @click="deleteTodo(todo.id)"
            ></el-button>
          </div>
        </div>
      </div>

      <el-empty v-else description="暂无待办事项"></el-empty>
    </el-card>

    <!-- 添加任务对话框 -->
    <el-dialog
      v-model="addDialogVisible"
      title="添加新任务"
      width="500px"
      :before-close="handleClose"
    >
      <el-form
        ref="addFormRef"
        :model="newTodo"
        :rules="todoRules"
        label-width="80px"
      >
        <el-form-item label="任务标题" prop="title">
          <el-input
            v-model="newTodo.title"
            placeholder="请输入任务标题"
            maxlength="200"
            show-word-limit
          ></el-input>
        </el-form-item>
        <el-form-item label="任务描述">
          <el-input
            v-model="newTodo.description"
            type="textarea"
            placeholder="请输入任务描述（可选）"
            :rows="3"
            maxlength="500"
            show-word-limit
          ></el-input>
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="addDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="addTodo" :loading="submitting">
            确定
          </el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import axios from 'axios';
import { ElCard, ElButton, ElCheckbox, ElTag, ElEmpty, ElDialog, ElForm, ElFormItem, ElInput, ElMessage, ElMessageBox } from 'element-plus';

const todos = ref([]);
const addDialogVisible = ref(false);
const submitting = ref(false);
const addFormRef = ref(null);

const newTodo = ref({
  title: '',
  description: ''
});

const todoRules = {
  title: [
    { required: true, message: '请输入任务标题', trigger: 'blur' },
    { min: 1, max: 200, message: '标题长度在 1 到 200 个字符', trigger: 'blur' }
  ]
};

// 计算属性
const totalTodos = computed(() => todos.value.length);
const completedTodos = computed(() => todos.value.filter(todo => todo.is_completed).length);
const pendingTodos = computed(() => todos.value.filter(todo => !todo.is_completed).length);

// 获取待办事项列表
const fetchTodos = async () => {
  try {
    const res = await axios.get('/api/todo/items/');
    todos.value = res.data.results || res.data;
  } catch (err) {
    console.error('获取待办事项失败:', err);
    ElMessage.error('获取待办事项失败');
  }
};

// 添加新任务
const addTodo = async () => {
  if (!addFormRef.value) return;
  
  try {
    const valid = await addFormRef.value.validate();
    if (!valid) return;
    
    submitting.value = true;
    
    await axios.post('/api/todo/items/', newTodo.value);
    
    ElMessage.success('任务添加成功！');
    addDialogVisible.value = false;
    resetForm();
    fetchTodos();
  } catch (err) {
    console.error('添加任务失败:', err);
    ElMessage.error('添加任务失败，请重试');
  } finally {
    submitting.value = false;
  }
};

// 切换任务完成状态
const toggleTodo = async (todo) => {
  try {
    await axios.patch(`/api/todo/items/${todo.id}/`, {
      is_completed: todo.is_completed
    });
    
    ElMessage.success(todo.is_completed ? '任务已完成！' : '任务已取消完成');
  } catch (err) {
    console.error('更新任务状态失败:', err);
    ElMessage.error('更新任务状态失败');
    // 回滚状态
    todo.is_completed = !todo.is_completed;
  }
};

// 删除任务
const deleteTodo = async (todoId) => {
  try {
    await ElMessageBox.confirm('此操作将永久删除该任务, 是否继续?', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    });
    
    await axios.delete(`/api/todo/items/${todoId}/`);
    ElMessage.success('删除成功!');
    fetchTodos();
  } catch (err) {
    if (err !== 'cancel') {
      console.error('删除任务失败:', err);
      ElMessage.error('删除任务失败，请重试');
    }
  }
};

// 显示添加对话框
const showAddDialog = () => {
  addDialogVisible.value = true;
};

// 关闭对话框
const handleClose = () => {
  addDialogVisible.value = false;
  resetForm();
};

// 重置表单
const resetForm = () => {
  if (addFormRef.value) {
    addFormRef.value.resetFields();
  }
  newTodo.value = {
    title: '',
    description: ''
  };
};

// 格式化日期
const formatDate = (dateString) => {
  const date = new Date(dateString);
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  });
};

onMounted(fetchTodos);
</script>

<style scoped>
.todo-manager-container {
  margin: 20px 0;
}

.todo-header {
  text-align: center;
  margin-bottom: 30px;
}

.todo-title {
  font-size: 28px;
  font-weight: 700;
  color: #303133;
  margin: 0 0 8px 0;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
}

.todo-title i {
  font-size: 32px;
  color: #409EFF;
}

.todo-subtitle {
  color: #909399;
  font-size: 14px;
  margin: 0;
}

.todo-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-bottom: 30px;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 20px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
}

.stat-icon {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: #409EFF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  color: white;
}

.stat-icon.completed {
  background: #67C23A;
}

.stat-icon.pending {
  background: #E6A23C;
}

.stat-content {
  flex: 1;
}

.stat-value {
  font-size: 24px;
  font-weight: 700;
  color: #303133;
  margin-bottom: 4px;
}

.stat-label {
  font-size: 14px;
  color: #909399;
}

.todo-card {
  border-radius: 16px;
  border: none;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.todo-actions {
  display: flex;
  gap: 15px;
  margin-bottom: 20px;
  padding-bottom: 20px;
  border-bottom: 1px solid #EBEEF5;
}

.todo-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.todo-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 12px;
  border: 1px solid #e9ecef;
  transition: all 0.3s ease;
}

.todo-item:hover {
  background: #ecf5ff;
  border-color: #b3d8ff;
}

.todo-item.completed {
  background: #f0f9ff;
  border-color: #b3e19d;
}

.todo-item.completed .todo-item-title {
  text-decoration: line-through;
  color: #909399;
}

.todo-content {
  display: flex;
  align-items: flex-start;
  gap: 15px;
  flex: 1;
}

.todo-checkbox {
  margin-top: 2px;
}

.todo-info {
  flex: 1;
}

.todo-item-title {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
  margin: 0 0 8px 0;
}

.todo-description {
  font-size: 14px;
  color: #606266;
  margin: 0 0 10px 0;
  line-height: 1.5;
}

.todo-meta {
  display: flex;
  align-items: center;
  gap: 15px;
}

.todo-date {
  font-size: 12px;
  color: #909399;
  display: flex;
  align-items: center;
  gap: 4px;
}

.todo-actions-item {
  margin-left: 15px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .todo-stats {
    grid-template-columns: 1fr;
    gap: 15px;
  }
  
  .todo-title {
    font-size: 24px;
    flex-direction: column;
    gap: 8px;
  }
  
  .todo-title i {
    font-size: 28px;
  }
  
  .todo-item {
    flex-direction: column;
    align-items: stretch;
    gap: 15px;
  }
  
  .todo-content {
    flex-direction: column;
    gap: 10px;
  }
  
  .todo-actions-item {
    margin-left: 0;
    align-self: flex-end;
  }
  
  .todo-actions {
    flex-direction: column;
    align-items: stretch;
  }
}

@media (max-width: 480px) {
  .todo-stats {
    gap: 10px;
  }
  
  .stat-card {
    padding: 15px;
  }
  
  .stat-icon {
    width: 40px;
    height: 40px;
    font-size: 16px;
  }
  
  .stat-value {
    font-size: 20px;
  }
  
  .todo-item {
    padding: 15px;
  }
}
</style>
