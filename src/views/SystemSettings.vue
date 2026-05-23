<template>
  <div class="system-settings-container">
    <div class="settings-content">
      <div class="settings-card">
        <div class="card-header">
          <span class="card-icon">👤</span>
          <h3 class="card-title">账户设置</h3>
        </div>
        
        <div class="account-info">
          <div class="avatar-section">
            <div class="avatar">👤</div>
            <div class="user-details">
              <span class="user-name">{{ username }}</span>
              <span class="user-email">{{ email }}</span>
            </div>
          </div>
        </div>

        <div class="settings-actions">
          <el-button type="primary" class="action-btn" @click="editProfile">
            ✏️ 编辑资料
          </el-button>
        </div>
      </div>

      <div class="settings-card">
        <div class="card-header">
          <span class="card-icon">⭐</span>
          <h3 class="card-title">个人收藏</h3>
        </div>
        
        <div class="favorites-section">
          <div v-if="favorites.length === 0" class="empty-favorites">
            <span class="empty-icon">📭</span>
            <p>暂无收藏的商品</p>
          </div>
          
          <div v-else class="favorites-list">
            <div v-for="(item, index) in favorites" :key="index" class="favorite-item">
              <div class="favorite-info">
                <span class="favorite-title">{{ item.title }}</span>
                <span class="favorite-price">¥{{ item.price }}</span>
              </div>
              <div class="favorite-actions">
                <el-button type="text" @click="goToDetail(item)">查看详情</el-button>
                <el-button type="text" @click="removeFavorite(index)">取消收藏</el-button>
              </div>
            </div>
          </div>
        </div>

        <div class="settings-actions">
          <router-link to="/favorites" class="action-btn secondary">
            📋 查看全部收藏
          </router-link>
        </div>
      </div>

      <div class="settings-card">
        <div class="card-header">
          <span class="card-icon">🔔</span>
          <h3 class="card-title">通知设置</h3>
        </div>
        
        <div class="notification-settings">
          <div class="notification-item">
            <span class="notification-label">价格提醒</span>
            <el-switch v-model="notifications.price" active-color="#667eea" />
          </div>
          <div class="notification-item">
            <span class="notification-label">每日报告</span>
            <el-switch v-model="notifications.daily" active-color="#667eea" />
          </div>
          <div class="notification-item">
            <span class="notification-label">促销通知</span>
            <el-switch v-model="notifications.promo" active-color="#667eea" />
          </div>
        </div>
      </div>

      <div class="settings-card">
        <div class="card-header">
          <span class="card-icon">⚙️</span>
          <h3 class="card-title">系统设置</h3>
        </div>
        
        <div class="system-settings-list">
          <div class="setting-item">
            <span class="setting-icon">🌙</span>
            <span class="setting-label">深色模式</span>
            <el-switch v-model="darkMode" active-color="#667eea" />
          </div>
          <div class="setting-item">
            <span class="setting-icon">🔄</span>
            <span class="setting-label">自动刷新</span>
            <el-switch v-model="autoRefresh" active-color="#667eea" />
          </div>
          <div class="setting-item">
            <span class="setting-icon">⏰</span>
            <span class="setting-label">刷新间隔</span>
            <el-select v-model="refreshInterval" class="interval-select">
              <el-option label="1分钟" :value="1" />
              <el-option label="5分钟" :value="5" />
              <el-option label="10分钟" :value="10" />
              <el-option label="30分钟" :value="30" />
            </el-select>
          </div>
        </div>
      </div>

      <div class="settings-card danger-card">
        <div class="card-header">
          <span class="card-icon">🚪</span>
          <h3 class="card-title">退出登录</h3>
        </div>
        
        <p class="logout-desc">退出后将清除当前会话，下次访问需要重新登录。</p>
        
        <div class="settings-actions">
          <el-button type="danger" class="logout-btn" @click="logout">
            🚪 退出登录
          </el-button>
        </div>
      </div>
    </div>

    <div class="settings-sidebar">
      <div class="sidebar-card">
        <h4 class="sidebar-title">📊 系统信息</h4>
        <div class="system-info">
          <div class="info-item">
            <span class="info-label">系统版本</span>
            <span class="info-value">v1.0.0</span>
          </div>
          <div class="info-item">
            <span class="info-label">更新日期</span>
            <span class="info-value">2024-01-15</span>
          </div>
          <div class="info-item">
            <span class="info-label">数据更新</span>
            <span class="info-value">{{ lastUpdate }}</span>
          </div>
        </div>
      </div>

      <div class="sidebar-card">
        <h4 class="sidebar-title">💡 提示</h4>
        <p class="tip-text">建议定期清理浏览器缓存以获得最佳体验。</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()
const username = ref('')
const email = ref('')
const lastUpdate = ref('刚刚')

const favorites = ref([
  { title: '无线蓝牙耳机 Pro', price: 299, shopName: '数码旗舰店' },
  { title: '机械键盘 RGB', price: 459, shopName: '外设专家' }
])

const notifications = ref({
  price: true,
  daily: false,
  promo: true
})

const darkMode = ref(false)
const autoRefresh = ref(true)
const refreshInterval = ref(5)

const logout = () => {
  sessionStorage.removeItem('username')
  username.value = ''
  ElMessage.success('已退出登录')
  router.push('/login')
}

const editProfile = () => {
  ElMessage.info('编辑资料功能开发中')
}

const goToDetail = (item) => {
  router.push({
    path: '/goods/detail',
    query: {
      title: item.title,
      name: item.shopName
    }
  })
}

const removeFavorite = (index) => {
  favorites.value.splice(index, 1)
  ElMessage.success('已取消收藏')
}

onMounted(() => {
  username.value = sessionStorage.getItem('username') || '用户'
  email.value = 'user@example.com'
})
</script>

<style scoped>
.system-settings-container {
  display: grid;
  grid-template-columns: 1fr 300px;
  gap: 24px;
  max-width: 1200px;
  margin: 0 auto;
}

.settings-content {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.settings-card {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.danger-card {
  border: 1px solid rgba(239, 68, 68, 0.2);
}

.card-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 20px;
  padding-bottom: 16px;
  border-bottom: 1px solid #e5e7eb;
}

.card-icon {
  font-size: 24px;
}

.card-title {
  font-size: 18px;
  font-weight: 600;
  color: #1f2937;
  margin: 0;
}

.account-info {
  margin-bottom: 20px;
}

.avatar-section {
  display: flex;
  align-items: center;
  gap: 16px;
}

.avatar {
  width: 64px;
  height: 64px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
}

.user-details {
  display: flex;
  flex-direction: column;
}

.user-name {
  font-size: 18px;
  font-weight: 600;
  color: #1f2937;
}

.user-email {
  font-size: 14px;
  color: #6b7280;
}

.settings-actions {
  margin-top: 20px;
}

.action-btn {
  padding: 10px 24px;
  border-radius: 10px;
  font-size: 14px;
  font-weight: 500;
}

.action-btn.secondary {
  background: #f3f4f6;
  color: #4b5563;
  border: none;
}

.empty-favorites {
  text-align: center;
  padding: 40px;
  color: #6b7280;
}

.empty-icon {
  font-size: 48px;
  display: block;
  margin-bottom: 12px;
}

.favorites-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.favorite-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  background: #f9fafb;
  border-radius: 10px;
}

.favorite-info {
  display: flex;
  flex-direction: column;
}

.favorite-title {
  font-size: 14px;
  font-weight: 500;
  color: #1f2937;
}

.favorite-price {
  font-size: 16px;
  font-weight: 600;
  color: #667eea;
  margin-top: 4px;
}

.favorite-actions {
  display: flex;
  gap: 12px;
}

.notification-settings {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.notification-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px;
  background: #f9fafb;
  border-radius: 10px;
}

.notification-label {
  font-size: 14px;
  color: #1f2937;
}

.system-settings-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.setting-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background: #f9fafb;
  border-radius: 10px;
}

.setting-icon {
  font-size: 18px;
}

.setting-label {
  flex: 1;
  font-size: 14px;
  color: #1f2937;
}

.interval-select {
  width: 100px;
}

.logout-desc {
  font-size: 14px;
  color: #6b7280;
  margin: 0 0 20px 0;
}

.logout-btn {
  padding: 10px 24px;
  border-radius: 10px;
  font-size: 14px;
  font-weight: 500;
}

.settings-sidebar {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.sidebar-card {
  background: white;
  border-radius: 16px;
  padding: 20px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.sidebar-title {
  font-size: 15px;
  font-weight: 600;
  color: #1f2937;
  margin: 0 0 16px 0;
}

.system-info {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.info-item {
  display: flex;
  justify-content: space-between;
}

.info-label {
  font-size: 13px;
  color: #6b7280;
}

.info-value {
  font-size: 13px;
  color: #1f2937;
  font-weight: 500;
}

.tip-text {
  font-size: 13px;
  color: #6b7280;
  line-height: 1.5;
  margin: 0;
}

@media (max-width: 900px) {
  .system-settings-container {
    grid-template-columns: 1fr;
  }
  
  .settings-sidebar {
    order: -1;
  }
}
</style>
