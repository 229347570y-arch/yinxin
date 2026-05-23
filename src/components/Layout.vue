<template>
  <div class="app-container">
    <aside class="sidebar">
      <div class="sidebar-header">
        <div class="logo">
          <span class="logo-icon">📊</span>
          <span class="logo-text">价格监测系统</span>
        </div>
      </div>

      <nav class="sidebar-menu">
        <el-menu
          :default-active="currentRoute"
          mode="vertical"
          background-color="#1e293b"
          text-color="#cbd5e1"
          active-text-color="#667eea"
          class="nav-menu"
          @select="handleMenuSelect"
        >
          <el-menu-item index="/">
            <template #icon>
              <span>📦</span>
            </template>
            <span>商品列表</span>
          </el-menu-item>

          <el-menu-item index="/import-data">
            <template #icon>
              <span>📥</span>
            </template>
            <span>导入数据分析</span>
          </el-menu-item>

          <!-- AI分析报告菜单已隐藏 -->
          <!-- <el-menu-item index="/ai-analysis">
            <template #icon>
              <span>🤖</span>
            </template>
            <span>AI分析报告</span>
          </el-menu-item> -->

          <el-menu-item index="/system-settings">
            <template #icon>
              <span>⚙️</span>
            </template>
            <span>系统设置</span>
          </el-menu-item>
        </el-menu>
      </nav>

      <div class="sidebar-footer">
        <div class="user-info">
          <span class="user-icon">👤</span>
          <span class="user-name">{{ username }}</span>
        </div>
      </div>
    </aside>

    <main class="main-content">
      <header class="content-header">
        <h2 class="page-title">{{ pageTitle }}</h2>
      </header>

      <div class="content-body">
        <router-view />
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()
const route = useRoute()
const username = ref('')

const pageTitleMap = {
  '/': '商品监控列表',
  '/import-data': '导入数据分析',
  '/ai-analysis': 'AI分析报告',
  '/system-settings': '系统设置',
  '/favorites': '个人收藏',
  '/goods/detail': '商品详情'
}

const currentRoute = computed(() => route.path)

const pageTitle = computed(() => {
  const path = route.path
  if (path.startsWith('/goods/detail')) return '商品详情'
  return pageTitleMap[path] || '价格监测系统'
})

const handleMenuSelect = (index) => {
  router.push(index)
}

const logout = () => {
  localStorage.removeItem('username')
  username.value = ''
  ElMessage.success('已退出登录')
  router.push('/login')
}

onMounted(() => {
  username.value = localStorage.getItem('username') || ''
  if (!username.value) {
    router.push('/login')
  }
})
</script>

<style scoped>
.app-container {
  display: flex;
  height: 100vh;
  overflow: hidden;
}

.sidebar {
  width: 260px;
  background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
  display: flex;
  flex-direction: column;
  box-shadow: 2px 0 10px rgba(0, 0, 0, 0.1);
}

.sidebar-header {
  padding: 24px;
  border-bottom: 1px solid #334155;
}

.logo {
  display: flex;
  align-items: center;
  gap: 12px;
}

.logo-icon {
  font-size: 28px;
}

.logo-text {
  font-size: 18px;
  font-weight: 700;
  color: #f1f5f9;
}

.sidebar-menu {
  flex: 1;
  padding: 16px;
}

.nav-menu {
  border: none;
}

.nav-menu .el-menu-item {
  height: 48px;
  line-height: 48px;
  margin-bottom: 8px;
  border-radius: 8px;
  transition: all 0.3s ease;
}

.nav-menu .el-menu-item:hover {
  background: rgba(102, 126, 234, 0.15);
}

.nav-menu .el-menu-item.is-active {
  background: linear-gradient(135deg, rgba(102, 126, 234, 0.3) 0%, rgba(118, 75, 162, 0.3) 100%);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.2);
}

.sidebar-footer {
  padding: 20px;
  border-top: 1px solid #334155;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 16px;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 8px;
}

.user-icon {
  font-size: 20px;
}

.user-name {
  font-size: 14px;
  color: #cbd5e1;
  font-weight: 500;
}

.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: linear-gradient(135deg, #f5f7fa 0%, #e4e8ec 100%);
  overflow-y: auto;
}

.content-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 24px 30px;
  background: #ffffff;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.page-title {
  font-size: 22px;
  font-weight: 700;
  color: #1f2937;
  margin: 0;
}

.content-body {
  flex: 1;
  padding: 24px 30px;
}

@media (max-width: 768px) {
  .sidebar {
    width: 60px;
  }

  .logo-text, .nav-menu span, .user-name {
    display: none;
  }

  .sidebar-header {
    padding: 16px;
    text-align: center;
  }

  .logo {
    justify-content: center;
  }

  .user-info {
    justify-content: center;
  }

  .content-header {
    padding: 16px;
  }

  .page-title {
    font-size: 18px;
  }

  .content-body {
    padding: 16px;
  }
}
</style>
