import { createRouter, createWebHistory } from 'vue-router'
import Layout from '../components/Layout.vue'
import Login from '../views/Login.vue'
import Register from '../views/Register.vue'
import MonitorList from '../views/MonitorList.vue'
import GoodsDetail from '../views/GoodsDetail.vue'
import ImportData from '../views/ImportData.vue'
import AIAnalysis from '../views/AIAnalysis.vue'
import SystemSettings from '../views/SystemSettings.vue'
import Favorites from '../views/Favorites.vue'

const routes = [
  { path: '/login', component: Login },
  { path: '/register', component: Register },
  {
    path: '/',
    component: Layout,
    redirect: '/monitor-list',
    children: [
      { path: '/monitor-list', component: MonitorList },
      { path: '/goods/detail', component: GoodsDetail },
      { path: '/import-data', component: ImportData },
      { path: '/ai-analysis', component: AIAnalysis },
      { path: '/system-settings', component: SystemSettings },
      { path: '/favorites', component: Favorites }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 添加路由守卫（使用 Vue Router 4 的新语法）
router.beforeEach((to, from) => {
  const username = sessionStorage.getItem('username')
  
  // 如果访问登录或注册页
  if (to.path === '/login' || to.path === '/register') {
    // 已登录的话重定向到商品列表
    if (username) {
      return '/monitor-list'
    }
    // 未登录允许访问
    return true
  } else {
    // 访问其他页面需要登录
    if (username) {
      return true
    }
    // 未登录重定向到登录页
    return '/login'
  }
})

export default router
