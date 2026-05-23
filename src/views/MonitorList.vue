<template>
  <div class="page-container">
    <div class="page-header">
      <div class="header-title">
        <h1 class="title">🛒 商品监控列表</h1>
        <p class="subtitle">实时追踪您关注的商品价格动态</p>
      </div>
    </div>

    <div v-if="loading" class="loading-container">
      <div class="loading-spinner"></div>
      <span class="loading-text">加载中...</span>
    </div>

    <div v-else class="table-container">
      <el-table 
        :data="tableData" 
        border
        stripe
        class="data-table"
        :header-cell-style="{ background: '#f8fafc', color: '#4b5563', fontWeight: '600' }"
        :row-class-name="(row, index) => index % 2 === 0 ? 'even-row' : 'odd-row'"
      >
        <el-table-column 
          label="商品名称" 
          prop="title" 
          min-width="400" 
          show-overflow-tooltip
          :cell-style="{ color: '#1f2937', fontSize: '14px' }"
        />
        <el-table-column 
          label="店铺名称" 
          prop="name" 
          min-width="200" 
          show-overflow-tooltip
          :cell-style="{ color: '#6b7280', fontSize: '14px' }"
        />

        <el-table-column label="操作" width="180">
          <template #default="scope">
            <div class="trend-section">
              <div class="mini-chart" :ref="el => initMiniChart(el, scope.row)"></div>
              <div class="action-buttons">
                <el-button 
                  type="primary" 
                  size="small" 
                  class="view-btn"
                  @click="goDetail(scope.row)"
                >
                  <span>👁 查看</span>
                </el-button>
                <el-button 
                  :type="isFavorite(scope.row) ? 'warning' : 'default'" 
                  size="small" 
                  class="favorite-btn"
                  @click="toggleFavorite(scope.row)"
                >
                  <span>{{ isFavorite(scope.row) ? '⭐' : '☆' }} 收藏</span>
                </el-button>
              </div>
            </div>
          </template>
        </el-table-column>

      </el-table>

      <el-pagination
        v-model:current-page="page"
        v-model:page-size="size"
        :total="total"
        class="pagination"
        background
        layout="total, sizes, prev, pager, next, jumper"
        @size-change="getData"
        @current-change="getData"
      />
    </div>

    <div v-if="!loading && tableData.length === 0" class="empty-state">
      <div class="empty-icon">📭</div>
      <p class="empty-title">暂无监控商品</p>
      <p class="empty-desc">添加您关注的商品开始价格监控吧</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import axios from 'axios'
import * as echarts from 'echarts'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()
const page = ref(1)
const size = ref(10)
const total = ref(0)
const tableData = ref([])
const loading = ref(false)
const charts = []
const favorites = ref([])

const loadFavorites = () => {
  const stored = localStorage.getItem('favorites')
  if (stored) {
    favorites.value = JSON.parse(stored)
  }
}

const isFavorite = (row) => {
  return favorites.value.some(item => item.title === row.title && item.shopName === row.name)
}

const toggleFavorite = (row) => {
  const index = favorites.value.findIndex(item => item.title === row.title && item.shopName === row.name)
  
  if (index > -1) {
    favorites.value.splice(index, 1)
    ElMessage.success('已取消收藏')
  } else {
    favorites.value.push({
      title: row.title,
      price: row.price,
      priceChange: Math.floor((Math.random() - 0.5) * 20),
      shopName: row.name
    })
    ElMessage.success('已添加收藏')
  }
  
  localStorage.setItem('favorites', JSON.stringify(favorites.value))
}

const getData = async () => {
  loading.value = true
  try {
    const res = await axios.get('http://localhost/monitor/list', {
      params: { page: page.value, size: size.value }
    })
    tableData.value = res.data.content || []
    total.value = res.data.totalElements || 0
  } catch (err) {
    console.error('请求失败', err)
  } finally {
    loading.value = false
  }
}

const initMiniChart = (el, row) => {
  if (!el) return
  const chart = echarts.init(el)
  charts.push(chart)

  const basePrice = row.price
  const priceData = [
    basePrice + (Math.random() - 0.5) * 10,
    basePrice + (Math.random() - 0.5) * 8,
    basePrice + (Math.random() - 0.5) * 12,
    basePrice + (Math.random() - 0.5) * 6,
    basePrice + (Math.random() - 0.5) * 10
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

const goDetail = (row) => {
  router.push({
    path: '/goods/detail',
    query: {
      title: row.title,
      name: row.name
    }
  })
}

onMounted(() => {
  loadFavorites()
  getData()
})

onUnmounted(() => charts.forEach(c => c.dispose()))
</script>

<style scoped>
.page-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #e4e8ec 100%);
  padding: 30px;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  flex-wrap: wrap;
  gap: 20px;
}

.header-title .title {
  font-size: 28px;
  font-weight: 700;
  color: #1f2937;
  margin: 0 0 8px 0;
}

.header-title .subtitle {
  font-size: 14px;
  color: #6b7280;
  margin: 0;
}

.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px;
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 4px solid #f3f4f6;
  border-top: 4px solid #667eea;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.loading-text {
  margin-top: 16px;
  color: #6b7280;
  font-size: 14px;
}

.table-container {
  background: #ffffff;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  padding: 24px;
}

.data-table {
  border-radius: 12px;
  overflow: hidden;
}

.data-table .even-row {
  background: #fafafa;
}

.data-table .odd-row {
  background: #ffffff;
}

.trend-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}

.mini-chart {
  width: 100%;
  height: 35px;
}

.action-buttons {
  display: flex;
  gap: 6px;
  width: 100%;
}

.view-btn {
  flex: 1;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 600;
  padding: 5px 8px;
  transition: all 0.3s ease;
}

.view-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
}

.favorite-btn {
  flex: 1;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 600;
  padding: 5px 8px;
  transition: all 0.3s ease;
}

.favorite-btn:hover {
  transform: translateY(-1px);
}

.pagination {
  margin-top: 20px;
  text-align: right;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 80px 40px;
  background: #ffffff;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.empty-icon {
  font-size: 64px;
  margin-bottom: 16px;
}

.empty-title {
  font-size: 18px;
  font-weight: 600;
  color: #1f2937;
  margin: 0 0 8px 0;
}

.empty-desc {
  font-size: 14px;
  color: #6b7280;
  margin: 0;
}

@media (max-width: 768px) {
  .page-container {
    padding: 15px;
  }
  
  .header-title .title {
    font-size: 24px;
  }
  
  .table-container {
    padding: 16px;
  }
}
</style>