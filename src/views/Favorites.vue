<template>
  <div class="favorites-container">
    <div class="favorites-header">
      <h2 class="favorites-title">⭐ 我的收藏</h2>
      <p class="favorites-count">共收藏 {{ favorites.length }} 件商品</p>
    </div>

    <div v-if="favorites.length === 0" class="empty-state">
      <div class="empty-icon">📭</div>
      <h3 class="empty-title">暂无收藏商品</h3>
      <p class="empty-desc">去商品列表添加您关注的商品吧</p>
      <router-link to="/monitor-list" class="empty-action">
        📦 浏览商品
      </router-link>
    </div>

    <div v-else class="favorites-grid">
      <div v-for="(item, index) in favorites" :key="index" class="favorite-card">
        <div class="card-header">
          <h3 class="card-title">{{ item.title }}</h3>
          <button class="remove-btn" @click="removeFavorite(index)">
            ✕
          </button>
        </div>
        
        <div class="card-body">
          <div class="price-section">
            <span class="current-price">¥{{ item.price }}</span>
            <span v-if="item.priceChange" :class="['price-change', item.priceChange > 0 ? 'up' : 'down']">
              {{ item.priceChange > 0 ? '↑' : '↓' }} {{ Math.abs(item.priceChange) }}
            </span>
          </div>
          
          <div class="shop-info">
            <span class="shop-icon">🏪</span>
            <span class="shop-name">{{ item.shopName }}</span>
          </div>
          
          <div class="mini-chart-wrapper">
            <div :ref="el => initMiniChart(el, item)" class="mini-chart"></div>
          </div>
        </div>
        
        <div class="card-footer">
          <el-button type="primary" @click="goToDetail(item)">
            👁 查看详情
          </el-button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import * as echarts from 'echarts'

const router = useRouter()
const favorites = ref([])
const charts = []

const loadFavorites = () => {
  const stored = localStorage.getItem('favorites')
  if (stored) {
    favorites.value = JSON.parse(stored)
  } else {
    favorites.value = [
      { title: '无线蓝牙耳机 Pro', price: 299, priceChange: -15, shopName: '数码旗舰店' },
      { title: '机械键盘 RGB', price: 459, priceChange: 20, shopName: '外设专家' },
      { title: '智能手表 Ultra', price: 1299, priceChange: -50, shopName: '智能穿戴馆' },
      { title: '便携式充电宝', price: 159, priceChange: 5, shopName: '数码配件店' }
    ]
    localStorage.setItem('favorites', JSON.stringify(favorites.value))
  }
}

const removeFavorite = (index) => {
  favorites.value.splice(index, 1)
  localStorage.setItem('favorites', JSON.stringify(favorites.value))
  ElMessage.success('已取消收藏')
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

const initMiniChart = (el, item) => {
  if (!el) return
  const chart = echarts.init(el)
  charts.push(chart)

  const basePrice = item.price
  const priceData = [
    basePrice + (Math.random() - 0.5) * 20,
    basePrice + (Math.random() - 0.5) * 15,
    basePrice + (Math.random() - 0.5) * 25,
    basePrice + (Math.random() - 0.5) * 18,
    basePrice + (Math.random() - 0.5) * 22
  ]

  const min = Math.min(...priceData)
  const max = Math.max(...priceData)
  const range = max - min || 1

  const normalizedData = priceData.map(p => ((p - min) / range) * 0.8 + 0.1)

  const isUpward = priceData[priceData.length - 1] >= priceData[0]
  const color = isUpward ? '#10b981' : '#ef4444'

  chart.setOption({
    grid: { top: 0, right: 0, bottom: 0, left: 0 },
    xAxis: { show: false },
    yAxis: { show: false },
    series: [{
      type: 'line',
      data: normalizedData,
      smooth: true,
      lineStyle: { color: color, width: 2 },
      itemStyle: { color: color },
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: isUpward ? 'rgba(16, 185, 129, 0.3)' : 'rgba(239, 68, 68, 0.3)' },
          { offset: 1, color: isUpward ? 'rgba(16, 185, 129, 0.05)' : 'rgba(239, 68, 68, 0.05)' }
        ])
      },
      symbol: 'none'
    }]
  })
}

onMounted(() => {
  loadFavorites()
})

onUnmounted(() => {
  charts.forEach(c => c.dispose())
})
</script>

<style scoped>
.favorites-container {
  max-width: 1200px;
  margin: 0 auto;
}

.favorites-header {
  margin-bottom: 30px;
}

.favorites-title {
  font-size: 28px;
  font-weight: 700;
  color: #1f2937;
  margin: 0 0 8px 0;
}

.favorites-count {
  font-size: 14px;
  color: #6b7280;
  margin: 0;
}

.empty-state {
  text-align: center;
  padding: 80px 40px;
  background: white;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.empty-icon {
  font-size: 80px;
  margin-bottom: 20px;
}

.empty-title {
  font-size: 20px;
  font-weight: 600;
  color: #1f2937;
  margin: 0 0 8px 0;
}

.empty-desc {
  font-size: 14px;
  color: #6b7280;
  margin: 0 0 20px 0;
}

.empty-action {
  display: inline-block;
  padding: 12px 32px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 600;
  text-decoration: none;
  transition: all 0.3s ease;
}

.empty-action:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

.favorites-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
}

.favorite-card {
  background: white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
}

.favorite-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.12);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  padding: 20px;
  border-bottom: 1px solid #f3f4f6;
}

.card-title {
  font-size: 16px;
  font-weight: 600;
  color: #1f2937;
  margin: 0;
  flex: 1;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.remove-btn {
  width: 28px;
  height: 28px;
  border: none;
  background: #f3f4f6;
  border-radius: 50%;
  font-size: 14px;
  color: #6b7280;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s ease;
}

.remove-btn:hover {
  background: #fee2e2;
  color: #dc2626;
}

.card-body {
  padding: 20px;
}

.price-section {
  display: flex;
  align-items: baseline;
  gap: 10px;
  margin-bottom: 12px;
}

.current-price {
  font-size: 28px;
  font-weight: 700;
  color: #667eea;
}

.price-change {
  font-size: 14px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 20px;
}

.price-change.up {
  background: rgba(16, 185, 129, 0.1);
  color: #059669;
}

.price-change.down {
  background: rgba(239, 68, 68, 0.1);
  color: #dc2626;
}

.shop-info {
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 16px;
}

.shop-icon {
  font-size: 16px;
}

.shop-name {
  font-size: 13px;
  color: #6b7280;
}

.mini-chart-wrapper {
  height: 50px;
}

.mini-chart {
  width: 100%;
  height: 100%;
}

.card-footer {
  padding: 16px 20px;
  background: #f9fafb;
}

.card-footer .el-button {
  width: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  border-radius: 10px;
  font-size: 14px;
  font-weight: 500;
}

@media (max-width: 768px) {
  .favorites-title {
    font-size: 24px;
  }
  
  .favorites-grid {
    grid-template-columns: 1fr;
  }
  
  .empty-icon {
    font-size: 60px;
  }
}
</style>
