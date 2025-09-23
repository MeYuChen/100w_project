<template>
  <div class="user-manager-container">
    <div class="user-header">
      <h3 class="user-title">
        <i class="el-icon-user"></i>
        用户信息管理
      </h3>
      <p class="user-subtitle">管理您的个人资料和账户设置</p>
    </div>

    <div class="user-content">
      <div class="user-profile-section">
        <el-card class="profile-card" shadow="hover">
          <template #header>
            <div class="card-header">
              <span>个人资料</span>
              <el-button type="primary" size="small" @click="showEditDialog">
                <i class="el-icon-edit"></i>
                编辑资料
              </el-button>
            </div>
          </template>
          
          <div class="profile-info">
            <div class="avatar-section">
              <el-avatar :size="80" :src="userProfile.avatar" icon="el-icon-user-solid"></el-avatar>
              <div class="avatar-info">
                <h4>{{ userProfile.username || 'demo_user' }}</h4>
                <p>{{ userProfile.email || 'demo@example.com' }}</p>
              </div>
            </div>
            
            <div class="profile-details">
              <div class="detail-row">
                <span class="detail-label">用户名：</span>
                <span class="detail-value">{{ userProfile.username || 'demo_user' }}</span>
              </div>
              <div class="detail-row">
                <span class="detail-label">邮箱：</span>
                <span class="detail-value">{{ userProfile.email || 'demo@example.com' }}</span>
              </div>
              <div class="detail-row">
                <span class="detail-label">手机号：</span>
                <span class="detail-value">{{ userProfile.phone_number || '未设置' }}</span>
              </div>
              <div class="detail-row">
                <span class="detail-label">注册时间：</span>
                <span class="detail-value">{{ formatDate(userProfile.date_joined) }}</span>
              </div>
              <div class="detail-row">
                <span class="detail-label">最后登录：</span>
                <span class="detail-value">{{ formatDate(userProfile.last_login) }}</span>
              </div>
            </div>
          </div>
        </el-card>
      </div>

      <div class="user-stats-section">
        <el-card class="stats-card" shadow="hover">
          <template #header>
            <span>账户统计</span>
          </template>
          
          <div class="stats-grid">
            <div class="stat-item">
              <div class="stat-icon">
                <i class="el-icon-coin"></i>
              </div>
              <div class="stat-content">
                <div class="stat-value">{{ totalRecords }}</div>
                <div class="stat-label">财务记录</div>
              </div>
            </div>
            
            <div class="stat-item">
              <div class="stat-icon">
                <i class="el-icon-list"></i>
              </div>
              <div class="stat-content">
                <div class="stat-value">{{ totalTodos }}</div>
                <div class="stat-label">待办事项</div>
              </div>
            </div>
            
            <div class="stat-item">
              <div class="stat-icon">
                <i class="el-icon-pie-chart"></i>
              </div>
              <div class="stat-content">
                <div class="stat-value">{{ savingsProgress }}%</div>
                <div class="stat-label">储蓄进度</div>
              </div>
            </div>
            
            <div class="stat-item">
              <div class="stat-icon">
                <i class="el-icon-time"></i>
              </div>
              <div class="stat-content">
                <div class="stat-value">{{ daysActive }}</div>
                <div class="stat-label">活跃天数</div>
              </div>
            </div>
          </div>
        </el-card>
      </div>

      <div class="user-actions-section">
        <el-card class="actions-card" shadow="hover">
          <template #header>
            <span>账户操作</span>
          </template>
          
          <div class="actions-grid">
            <el-button type="primary" icon="el-icon-edit" @click="showEditDialog">
              编辑个人资料
            </el-button>
            <el-button type="success" icon="el-icon-key" @click="showPasswordDialog">
              修改密码
            </el-button>
            <el-button type="warning" icon="el-icon-download" @click="exportData">
              导出数据
            </el-button>
            <el-button type="danger" icon="el-icon-delete" @click="showDeleteDialog">
              删除账户
            </el-button>
          </div>
        </el-card>
      </div>
    </div>

    <!-- 编辑资料对话框 -->
    <el-dialog
      v-model="editDialogVisible"
      title="编辑个人资料"
      width="500px"
    >
      <el-form
        ref="editFormRef"
        :model="editForm"
        :rules="editRules"
        label-width="80px"
      >
        <el-form-item label="用户名" prop="username">
          <el-input v-model="editForm.username" disabled></el-input>
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="editForm.email"></el-input>
        </el-form-item>
        <el-form-item label="手机号" prop="phone_number">
          <el-input v-model="editForm.phone_number" placeholder="请输入手机号"></el-input>
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="editDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="updateProfile" :loading="updating">
            确定
          </el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 修改密码对话框 -->
    <el-dialog
      v-model="passwordDialogVisible"
      title="修改密码"
      width="400px"
    >
      <el-form
        ref="passwordFormRef"
        :model="passwordForm"
        :rules="passwordRules"
        label-width="100px"
      >
        <el-form-item label="当前密码" prop="current_password">
          <el-input
            v-model="passwordForm.current_password"
            type="password"
            show-password
          ></el-input>
        </el-form-item>
        <el-form-item label="新密码" prop="new_password">
          <el-input
            v-model="passwordForm.new_password"
            type="password"
            show-password
          ></el-input>
        </el-form-item>
        <el-form-item label="确认密码" prop="confirm_password">
          <el-input
            v-model="passwordForm.confirm_password"
            type="password"
            show-password
          ></el-input>
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="passwordDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="updatePassword" :loading="updating">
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
import { ElCard, ElButton, ElAvatar, ElDialog, ElForm, ElFormItem, ElInput, ElMessage, ElMessageBox } from 'element-plus';

const userProfile = ref({
  username: 'demo_user',
  email: 'demo@example.com',
  phone_number: '',
  date_joined: new Date(),
  last_login: new Date(),
  avatar: ''
});

const editDialogVisible = ref(false);
const passwordDialogVisible = ref(false);
const updating = ref(false);
const editFormRef = ref(null);
const passwordFormRef = ref(null);

const editForm = ref({
  username: '',
  email: '',
  phone_number: ''
});

const passwordForm = ref({
  current_password: '',
  new_password: '',
  confirm_password: ''
});

const editRules = {
  email: [
    { type: 'email', message: '请输入正确的邮箱地址', trigger: 'blur' }
  ],
  phone_number: [
    { pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号', trigger: 'blur' }
  ]
};

const passwordRules = {
  current_password: [
    { required: true, message: '请输入当前密码', trigger: 'blur' }
  ],
  new_password: [
    { required: true, message: '请输入新密码', trigger: 'blur' },
    { min: 6, message: '密码长度不能少于6位', trigger: 'blur' }
  ],
  confirm_password: [
    { required: true, message: '请确认新密码', trigger: 'blur' },
    {
      validator: (rule, value, callback) => {
        if (value !== passwordForm.value.new_password) {
          callback(new Error('两次输入的密码不一致'));
        } else {
          callback();
        }
      },
      trigger: 'blur'
    }
  ]
};

// 计算属性
const totalRecords = computed(() => 0); // 可以从API获取
const totalTodos = computed(() => 0); // 可以从API获取
const savingsProgress = computed(() => 0); // 可以从API获取
const daysActive = computed(() => {
  if (!userProfile.value.date_joined) return 0;
  const now = new Date();
  const joined = new Date(userProfile.value.date_joined);
  return Math.floor((now - joined) / (1000 * 60 * 60 * 24));
});

// 获取用户资料
const fetchUserProfile = async () => {
  try {
    const res = await axios.get('/api/users/profile/');
    userProfile.value = { ...userProfile.value, ...res.data };
    editForm.value = {
      username: userProfile.value.username,
      email: userProfile.value.email,
      phone_number: userProfile.value.phone_number || ''
    };
  } catch (err) {
    console.error('获取用户资料失败:', err);
    // 使用默认值
  }
};

// 显示编辑对话框
const showEditDialog = () => {
  editDialogVisible.value = true;
};

// 显示密码对话框
const showPasswordDialog = () => {
  passwordDialogVisible.value = true;
};

// 更新个人资料
const updateProfile = async () => {
  if (!editFormRef.value) return;
  
  try {
    const valid = await editFormRef.value.validate();
    if (!valid) return;
    
    updating.value = true;
    
    await axios.patch('/api/users/profile/', editForm.value);
    
    ElMessage.success('个人资料更新成功！');
    editDialogVisible.value = false;
    fetchUserProfile();
  } catch (err) {
    console.error('更新个人资料失败:', err);
    ElMessage.error('更新个人资料失败，请重试');
  } finally {
    updating.value = false;
  }
};

// 更新密码
const updatePassword = async () => {
  if (!passwordFormRef.value) return;
  
  try {
    const valid = await passwordFormRef.value.validate();
    if (!valid) return;
    
    updating.value = true;
    
    await axios.post('/api/users/change-password/', {
      current_password: passwordForm.value.current_password,
      new_password: passwordForm.value.new_password
    });
    
    ElMessage.success('密码修改成功！');
    passwordDialogVisible.value = false;
    resetPasswordForm();
  } catch (err) {
    console.error('修改密码失败:', err);
    ElMessage.error('修改密码失败，请重试');
  } finally {
    updating.value = false;
  }
};

// 导出数据
const exportData = async () => {
  try {
    ElMessage.info('数据导出功能开发中...');
  } catch (err) {
    console.error('导出数据失败:', err);
    ElMessage.error('导出数据失败');
  }
};

// 显示删除对话框
const showDeleteDialog = () => {
  ElMessageBox.confirm(
    '删除账户将永久删除您的所有数据，此操作不可恢复。确定要删除账户吗？',
    '删除账户',
    {
      confirmButtonText: '确定删除',
      cancelButtonText: '取消',
      type: 'error',
    }
  ).then(() => {
    ElMessage.info('账户删除功能开发中...');
  }).catch(() => {
    // 用户取消
  });
};

// 重置密码表单
const resetPasswordForm = () => {
  if (passwordFormRef.value) {
    passwordFormRef.value.resetFields();
  }
  passwordForm.value = {
    current_password: '',
    new_password: '',
    confirm_password: ''
  };
};

// 格式化日期
const formatDate = (dateString) => {
  if (!dateString) return '未知';
  const date = new Date(dateString);
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  });
};

onMounted(fetchUserProfile);
</script>

<style scoped>
.user-manager-container {
  margin: 20px 0;
}

.user-header {
  text-align: center;
  margin-bottom: 30px;
}

.user-title {
  font-size: 28px;
  font-weight: 700;
  color: #303133;
  margin: 0 0 8px 0;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
}

.user-title i {
  font-size: 32px;
  color: #409EFF;
}

.user-subtitle {
  color: #909399;
  font-size: 14px;
  margin: 0;
}

.user-content {
  display: grid;
  grid-template-columns: 1fr;
  gap: 30px;
}

.profile-card,
.stats-card,
.actions-card {
  border-radius: 16px;
  border: none;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: 600;
}

.profile-info {
  display: flex;
  gap: 30px;
  align-items: flex-start;
}

.avatar-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 15px;
}

.avatar-info {
  text-align: center;
}

.avatar-info h4 {
  font-size: 18px;
  font-weight: 600;
  color: #303133;
  margin: 0 0 5px 0;
}

.avatar-info p {
  font-size: 14px;
  color: #909399;
  margin: 0;
}

.profile-details {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.detail-row {
  display: flex;
  align-items: center;
  gap: 10px;
}

.detail-label {
  font-weight: 600;
  color: #606266;
  min-width: 80px;
}

.detail-value {
  color: #303133;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 12px;
  transition: all 0.3s ease;
}

.stat-item:hover {
  background: #ecf5ff;
  transform: translateY(-2px);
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

.actions-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 15px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .user-title {
    font-size: 24px;
    flex-direction: column;
    gap: 8px;
  }
  
  .user-title i {
    font-size: 28px;
  }
  
  .profile-info {
    flex-direction: column;
    gap: 20px;
    text-align: center;
  }
  
  .stats-grid {
    grid-template-columns: 1fr;
    gap: 15px;
  }
  
  .actions-grid {
    grid-template-columns: 1fr;
    gap: 10px;
  }
  
  .stat-item {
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
}

@media (max-width: 480px) {
  .user-content {
    gap: 20px;
  }
  
  .detail-row {
    flex-direction: column;
    align-items: flex-start;
    gap: 5px;
  }
  
  .detail-label {
    min-width: auto;
  }
}
</style>
