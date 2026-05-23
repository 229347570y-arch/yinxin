<template>
<div class="login-bg">
  <div class="login-container">
    <div class="login-card">
      <div class="card-header">
        <div class="logo">
          <span class="logo-icon">🛒</span>
          <h1 class="logo-title">商品监控系统</h1>
        </div>
        <p class="card-subtitle">实时追踪商品价格，智能预测未来走势</p>
      </div>
      
      <el-form :model="form" label-width="0" class="login-form">
        <el-form-item class="form-item">
          <div class="input-wrapper">
            <span class="input-icon">👤</span>
            <el-input 
              v-model="form.username" 
              placeholder="请输入用户名" 
              class="input-field"
              size="large"
            ></el-input>
          </div>
        </el-form-item>
        <el-form-item class="form-item">
          <div class="input-wrapper">
            <span class="input-icon">🔒</span>
            <el-input 
              v-model="form.password" 
              type="password" 
              placeholder="请输入密码" 
              class="input-field"
              size="large"
            ></el-input>
          </div>
        </el-form-item>
        <el-form-item class="form-item">
          <el-button type="primary" class="login-btn" @click="login" :loading="loading">
            <span class="btn-text">{{ loading ? '登录中...' : '登 录' }}</span>
          </el-button>
        </el-form-item>
      </el-form>
      
      <div class="card-footer">
        <span class="register-link">没有账号？</span>
        <span @click="$router.push('/register')" class="register-btn">立即注册</span>
      </div>
    </div>
  </div>
</div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import axios from 'axios'

const router = useRouter()
const loading = ref(false)
const form = reactive({
  username: '',
  password: ''
})

const login = async () => {
  if (!form.username || !form.password) {
    ElMessage.warning('用户名和密码不能为空')
    return
  }
  
  loading.value = true
  
  try {
    const params = new URLSearchParams()
    params.append('username', form.username)
    params.append('password', form.password)
    
    const response = await axios.post('/user/login', params, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    })
    
    if (response.data.success) {
      sessionStorage.setItem('username', form.username)
      ElMessage.success('登录成功')
      router.push('/monitor-list')
    } else {
      ElMessage.error(response.data.message || '登录失败')
    }
  } catch (error) {
    console.error('登录请求失败:', error)
    if (error.response) {
      ElMessage.error(error.response.data.message || error.response.data.msg || '登录失败')
    } else {
      ElMessage.error('登录失败，请稍后重试')
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-bg {
  width: 100vw;
  height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
  overflow: hidden;
}

.login-bg::before {
  content: '';
  position: absolute;
  width: 400px;
  height: 400px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 50%;
  top: -100px;
  right: -100px;
}

.login-bg::after {
  content: '';
  position: absolute;
  width: 300px;
  height: 300px;
  background: rgba(255, 255, 255, 0.08);
  border-radius: 50%;
  bottom: -50px;
  left: -50px;
}

.login-container {
  z-index: 1;
  width: 100%;
  max-width: 420px;
  padding: 20px;
}

.login-card {
  background: rgba(255, 255, 255, 0.98);
  backdrop-filter: blur(10px);
  border-radius: 24px;
  padding: 48px 40px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
}

.card-header {
  text-align: center;
  margin-bottom: 40px;
}

.logo {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}

.logo-icon {
  font-size: 48px;
}

.logo-title {
  font-size: 28px;
  font-weight: 700;
  color: #1f2937;
  margin: 0;
}

.card-subtitle {
  font-size: 14px;
  color: #6b7280;
  margin-top: 8px;
}

.login-form {
  margin-bottom: 24px;
}

.form-item {
  margin-bottom: 20px;
}

.input-wrapper {
  position: relative;
}

.input-icon {
  position: absolute;
  left: 16px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 18px;
  color: #9ca3af;
}

.input-field {
  width: 100%;
  height: 48px;
  padding-left: 50px;
  border-radius: 12px;
  border: 2px solid #e5e7eb;
  transition: all 0.3s ease;
}

.input-field:focus {
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.login-btn {
  width: 100%;
  height: 52px;
  border-radius: 12px;
  font-size: 16px;
  font-weight: 600;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
  transition: all 0.3s ease;
}

.login-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
}

.btn-text {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.card-footer {
  text-align: center;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 8px;
}

.register-link {
  font-size: 14px;
  color: #6b7280;
}

.register-btn {
  font-size: 14px;
  font-weight: 600;
  color: #667eea;
  cursor: pointer;
  transition: color 0.3s ease;
}

.register-btn:hover {
  color: #764ba2;
  text-decoration: underline;
}

@media (max-width: 480px) {
  .login-card {
    padding: 32px 24px;
  }
  
  .logo-title {
    font-size: 24px;
  }
  
  .input-field {
    height: 44px;
  }
  
  .login-btn {
    height: 48px;
  }
}
</style>
