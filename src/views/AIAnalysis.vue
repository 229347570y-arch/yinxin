<template>
  <div class="ai-analysis-container">
    <div class="analysis-header">
      <div class="header-info">
        <h2 class="main-title">🤖 AI智能分析报告</h2>
        <p class="main-desc">基于历史数据的深度分析与洞察</p>
      </div>
      <div class="header-stats">
        <div class="stat-card">
          <span class="stat-icon">📊</span>
          <span class="stat-value">{{ analysisCount }}</span>
          <span class="stat-label">分析次数</span>
        </div>
      </div>
    </div>

    <div class="analysis-content">
      <div class="section-card">
        <div class="section-header">
          <span class="section-icon">📈</span>
          <h3 class="section-title">数据分析概览</h3>
        </div>
        <div class="overview-grid">
          <div class="overview-item">
            <span class="item-label">监控商品数</span>
            <span class="item-value">{{ overviewData.goodsCount }}</span>
          </div>
          <div class="overview-item">
            <span class="item-label">数据总条数</span>
            <span class="item-value">{{ overviewData.totalData }}</span>
          </div>
          <div class="overview-item">
            <span class="item-label">平均价格</span>
            <span class="item-value">¥{{ overviewData.avgPrice }}</span>
          </div>
          <div class="overview-item">
            <span class="item-label">价格波动</span>
            <span class="item-value">{{ overviewData.volatility }}%</span>
          </div>
        </div>
      </div>

      <div class="section-card">
        <div class="section-header">
          <span class="section-icon">📉</span>
          <h3 class="section-title">价格趋势分析</h3>
        </div>
        <div class="chart-wrapper">
          <div ref="trendChartRef" class="chart"></div>
        </div>
      </div>

      <div class="section-card">
        <div class="section-header">
          <span class="section-icon">💡</span>
          <h3 class="section-title">智能洞察</h3>
        </div>
        <div class="insights-list">
          <div v-for="(insight, index) in insights" :key="index" class="insight-item">
            <div class="insight-icon">{{ insight.icon }}</div>
            <div class="insight-content">
              <h4 class="insight-title">{{ insight.title }}</h4>
              <p class="insight-desc">{{ insight.description }}</p>
              <span :class="['insight-tag', insight.type]">{{ insight.tag }}</span>
            </div>
          </div>
        </div>
      </div>

      <div class="section-card">
        <div class="section-header">
          <span class="section-icon">🎯</span>
          <h3 class="section-title">购买建议</h3>
        </div>
        <div class="suggestions-grid">
          <div v-for="(suggestion, index) in suggestions" :key="index" class="suggestion-card">
            <div class="suggestion-icon">{{ suggestion.icon }}</div>
            <h4 class="suggestion-title">{{ suggestion.title }}</h4>
            <p class="suggestion-desc">{{ suggestion.description }}</p>
            <div class="suggestion-action">
              <el-button :type="suggestion.type" size="small">{{ suggestion.action }}</el-button>
            </div>
          </div>
        </div>
      </div>

      <div class="section-card">
        <div class="section-header">
          <span class="section-icon">🔮</span>
          <h3 class="section-title">未来预测</h3>
        </div>
        <div class="predict-wrapper">
          <div ref="predictChartRef" class="chart"></div>
        </div>
        <div class="predict-summary">
          <div class="summary-item">
            <span class="summary-label">预计明年均价</span>
            <span class="summary-value">¥{{ predictSummary.avgPrice }}</span>
          </div>
          <div class="summary-item">
            <span class="summary-label">最低预测价</span>
            <span class="summary-value">¥{{ predictSummary.minPrice }}</span>
          </div>
          <div class="summary-item">
            <span class="summary-label">最高预测价</span>
            <span class="summary-value">¥{{ predictSummary.maxPrice }}</span>
          </div>
        </div>
      </div>
    </div>

    <div class="analysis-footer">
      <el-button type="primary" class="export-btn">
        📄 导出报告
      </el-button>
      <el-button class="refresh-btn" @click="refreshAnalysis">
        🔄 刷新分析
      </el-button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import * as echarts from 'echarts'

const analysisCount = ref(12)
const trendChartRef = ref(null)
const predictChartRef = ref(null)

const overviewData = ref({
  goodsCount: 8,
  totalData: 1247,
  avgPrice: 156.80,
  volatility: 18.5
})

const insights = ref([
  {
    icon: '🔥',
    title: '热门商品',
    description: '商品"无线蓝牙耳机"近期价格下降明显，降幅达15%，建议关注。',
    type: 'warning',
    tag: '价格下降'
  },
  {
    icon: '📈',
    title: '涨价预警',
    description: '商品"智能手表"连续3周价格上涨，可能受供应链影响。',
    type: 'danger',
    tag: '价格上涨'
  },
  {
    icon: '💎',
    title: '性价比推荐',
    description: '商品"机械键盘"当前价格低于历史平均价12%，是入手好时机。',
    type: 'success',
    tag: '推荐购买'
  },
  {
    icon: '📉',
    title: '季节性波动',
    description: '电子产品在618、双11期间价格通常会有较大幅度下降。',
    type: 'info',
    tag: '市场规律'
  }
])

const suggestions = ref([
  {
    icon: '🎯',
    title: '立即购买',
    description: '当前价格处于历史低位，建议立即购买锁定优惠。',
    type: 'success',
    action: '查看商品'
  },
  {
    icon: '⏳',
    title: '观望等待',
    description: '价格近期可能下降，建议等待最佳时机。',
    type: 'warning',
    action: '设置提醒'
  },
  {
    icon: '🔍',
    title: '持续关注',
    description: '价格波动较大，建议持续监控价格变化。',
    type: 'info',
    action: '添加监控'
  }
])

const predictSummary = ref({
  avgPrice: 148.50,
  minPrice: 125.00,
  maxPrice: 175.00
})

const renderTrendChart = () => {
  if (!trendChartRef.value) return
  
  const chart = echarts.init(trendChartRef.value)
  const months = ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月']
  const prices = [165, 162, 158, 155, 152, 148, 150, 153, 156, 154, 149, 156]

  const option = {
    tooltip: {
      trigger: 'axis',
      formatter: '{b}<br/>价格: ¥{c}'
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      top: '10%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: months,
      axisLabel: { color: '#6b7280' },
      axisLine: { lineStyle: { color: '#e5e7eb' } }
    },
    yAxis: {
      type: 'value',
      axisLabel: { color: '#6b7280', formatter: '¥{value}' },
      axisLine: { lineStyle: { color: '#e5e7eb' } },
      splitLine: { lineStyle: { color: '#f3f4f6', type: 'dashed' } }
    },
    series: [{
      type: 'line',
      data: prices,
      smooth: true,
      lineStyle: { width: 3, color: '#667eea' },
      itemStyle: { color: '#667eea' },
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(102, 126, 234, 0.3)' },
          { offset: 1, color: 'rgba(102, 126, 234, 0.05)' }
        ])
      }
    }]
  }

  chart.setOption(option)
}

const renderPredictChart = () => {
  if (!predictChartRef.value) return
  
  const chart = echarts.init(predictChartRef.value)
  const months = ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月']
  const prices = [150, 145, 142, 138, 135, 138, 142, 148, 152, 155, 150, 158]

  const option = {
    tooltip: {
      trigger: 'axis',
      formatter: '{b}<br/>预测价格: ¥{c}'
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      top: '10%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: months,
      axisLabel: { color: '#6b7280' },
      axisLine: { lineStyle: { color: '#e5e7eb' } }
    },
    yAxis: {
      type: 'value',
      axisLabel: { color: '#6b7280', formatter: '¥{value}' },
      axisLine: { lineStyle: { color: '#e5e7eb' } },
      splitLine: { lineStyle: { color: '#f3f4f6', type: 'dashed' } }
    },
    series: [{
      type: 'line',
      data: prices,
      smooth: true,
      lineStyle: { width: 3, color: '#3b82f6', type: 'dashed' },
      itemStyle: { color: '#3b82f6' },
      symbol: 'diamond',
      symbolSize: 8,
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(59, 130, 246, 0.2)' },
          { offset: 1, color: 'rgba(59, 130, 246, 0.03)' }
        ])
      }
    }]
  }

  chart.setOption(option)
}

const refreshAnalysis = () => {
  analysisCount.value++
  overviewData.value = {
    goodsCount: Math.floor(Math.random() * 10) + 5,
    totalData: Math.floor(Math.random() * 500) + 1000,
    avgPrice: (Math.random() * 50 + 130).toFixed(2),
    volatility: (Math.random() * 10 + 10).toFixed(1)
  }
}

onMounted(() => {
  renderTrendChart()
  renderPredictChart()
})
</script>

<style scoped>
.ai-analysis-container {
  max-width: 1200px;
  margin: 0 auto;
}

.analysis-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  flex-wrap: wrap;
  gap: 20px;
}

.main-title {
  font-size: 28px;
  font-weight: 700;
  color: #1f2937;
  margin: 0 0 8px 0;
}

.main-desc {
  font-size: 14px;
  color: #6b7280;
  margin: 0;
}

.header-stats {
  display: flex;
  gap: 20px;
}

.stat-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 16px 24px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.stat-icon {
  font-size: 24px;
  margin-bottom: 4px;
}

.stat-value {
  font-size: 24px;
  font-weight: 700;
  color: #667eea;
}

.stat-label {
  font-size: 12px;
  color: #9ca3af;
}

.analysis-content {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.section-card {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.section-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 20px;
}

.section-icon {
  font-size: 24px;
}

.section-title {
  font-size: 18px;
  font-weight: 600;
  color: #1f2937;
  margin: 0;
}

.overview-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 16px;
}

.overview-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20px;
  background: #f9fafb;
  border-radius: 12px;
}

.item-label {
  font-size: 13px;
  color: #6b7280;
  margin-bottom: 8px;
}

.item-value {
  font-size: 24px;
  font-weight: 700;
  color: #1f2937;
}

.chart-wrapper, .predict-wrapper {
  height: 350px;
}

.chart {
  width: 100%;
  height: 100%;
}

.insights-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 16px;
}

.insight-item {
  display: flex;
  gap: 14px;
  padding: 20px;
  background: #f9fafb;
  border-radius: 12px;
}

.insight-icon {
  font-size: 28px;
  flex-shrink: 0;
}

.insight-content {
  flex: 1;
}

.insight-title {
  font-size: 15px;
  font-weight: 600;
  color: #1f2937;
  margin: 0 0 6px 0;
}

.insight-desc {
  font-size: 13px;
  color: #6b7280;
  margin: 0 0 10px 0;
  line-height: 1.5;
}

.insight-tag {
  display: inline-block;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
}

.insight-tag.success {
  background: rgba(16, 185, 129, 0.1);
  color: #059669;
}

.insight-tag.warning {
  background: rgba(251, 191, 36, 0.1);
  color: #d97706;
}

.insight-tag.danger {
  background: rgba(239, 68, 68, 0.1);
  color: #dc2626;
}

.insight-tag.info {
  background: rgba(59, 130, 246, 0.1);
  color: #2563eb;
}

.suggestions-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 16px;
}

.suggestion-card {
  padding: 24px;
  background: #f9fafb;
  border-radius: 12px;
  text-align: center;
}

.suggestion-icon {
  font-size: 32px;
  margin-bottom: 12px;
}

.suggestion-title {
  font-size: 15px;
  font-weight: 600;
  color: #1f2937;
  margin: 0 0 8px 0;
}

.suggestion-desc {
  font-size: 13px;
  color: #6b7280;
  margin: 0 0 16px 0;
  line-height: 1.5;
}

.suggestion-action {
  margin-top: auto;
}

.predict-summary {
  display: flex;
  justify-content: center;
  gap: 40px;
  margin-top: 20px;
  padding-top: 20px;
  border-top: 1px solid #e5e7eb;
}

.summary-item {
  text-align: center;
}

.summary-label {
  display: block;
  font-size: 13px;
  color: #6b7280;
  margin-bottom: 4px;
}

.summary-value {
  font-size: 20px;
  font-weight: 700;
  color: #1f2937;
}

.analysis-footer {
  display: flex;
  justify-content: center;
  gap: 16px;
  margin-top: 30px;
}

.export-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  border-radius: 12px;
  padding: 12px 32px;
  font-size: 14px;
  font-weight: 600;
}

.refresh-btn {
  border-radius: 12px;
  padding: 12px 32px;
  font-size: 14px;
  font-weight: 600;
}

@media (max-width: 768px) {
  .analysis-header {
    flex-direction: column;
    align-items: flex-start;
  }
  
  .main-title {
    font-size: 24px;
  }
  
  .chart-wrapper, .predict-wrapper {
    height: 280px;
  }
  
  .insights-list {
    grid-template-columns: 1fr;
  }
  
  .predict-summary {
    gap: 20px;
    flex-wrap: wrap;
  }
  
  .analysis-footer {
    flex-direction: column;
  }
  
  .export-btn, .refresh-btn {
    width: 100%;
  }
}
</style>
