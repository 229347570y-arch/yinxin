<template>
<div class="register-bg">
  <div class="register-container">
    <div class="register-card">
      <div class="card-header">
        <div class="logo">
          <span class="logo-icon">🎯</span>
          <h1 class="logo-title">创建新账号</h1>
        </div>
        <p class="card-subtitle">开启您的商品价格监控之旅</p>
      </div>
      
      <el-form :model="form" label-width="0" class="register-form">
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
          <el-button type="primary" class="register-btn" @click="register" :loading="loading">
            <span class="btn-text">{{ loading ? '注册中...' : '注 册' }}</span>
          </el-button>
        </el-form-item>
      </el-form>
      
      <div class="card-footer">
        <span class="login-link">已有账号？</span>
        <span @click="$router.push('/login')" class="login-btn">立即登录</span>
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

const register = async () => {
  if (!form.username || !form.password) {
    ElMessage.warning('用户名和密码不能为空')
    return
  }
  
  loading.value = true
  
  try {
    const params = new URLSearchParams()
    params.append('username', form.username)
    params.append('password', form.password)
    
    const response = await axios.post('/user/register', params, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    })
    
    if (response.data.success) {
      ElMessage.success('注册成功，请登录')
      router.push('/login')
    } else {
      ElMessage.error(response.data.message || '注册失败')
    }
  } catch (error) {
    console.error('注册请求失败:', error)
    if (error.response) {
      ElMessage.error(error.response.data.message || error.response.data.msg || '注册失败')
    } else {
      ElMessage.error('注册失败，请稍后重试')
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.register-bg {
  width: 100vw;
  height: 100vh;
  background: linear-gradient(135deg, #11998e 0%, #38ef7d 50%, #01a3a4 100%);
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
  overflow: hidden;
}

.register-bg::before {
  content: '';
  position: absolute;
  width: 400px;
  height: 400px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 50%;
  top: -100px;
  right: -100px;
}

.register-bg::after {
  content: '';
  position: absolute;
  width: 300px;
  height: 300px;
  background: rgba(255, 255, 255, 0.08);
  border-radius: 50%;
  bottom: -50px;
  left: -50px;
}

.register-container {
  z-index: 1;
  width: 100%;
  max-width: 420px;
  padding: 20px;
}

.register-card {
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

.register-form {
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
  border-color: #11998e;
  box-shadow: 0 0 0 3px rgba(17, 153, 142, 0.1);
}

.register-btn {
  width: 100%;
  height: 52px;
  border-radius: 12px;
  font-size: 16px;
  font-weight: 600;
  background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
  border: none;
  box-shadow: 0 4px 15px rgba(17, 153, 142, 0.4);
  transition: all 0.3s ease;
}

.register-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(17, 153, 142, 0.5);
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

.login-link {
  font-size: 14px;
  color: #6b7280;
}

.login-btn {
  font-size: 14px;
  font-weight: 600;
  color: #11998e;
  cursor: pointer;
  transition: color 0.3s ease;
}

.login-btn:hover {
  color: #01a3a4;
  text-decoration: underline;
}

@media (max-width: 480px) {
  .register-card {
    padding: 32px 24px;
  }
  
  .logo-title {
    font-size: 24px;
  }
  
  .input-field {
    height: 44px;
  }
  
  .register-btn {
    height: 48px;
  }
}
</style>
