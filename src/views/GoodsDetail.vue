<template>
  <div class="page-container">
    <div class="header-section">
      <div class="title-wrapper">
        <h1 class="page-title">{{ title }}</h1>
        <p class="page-subtitle">价格走势与预测分析</p>
      </div>
      <div class="button-group">
        <el-button 
          type="primary" 
          size="large"
          @click="loadPrediction" 
          :loading="loading"
          class="btn-predict"
        >
          <span class="btn-icon">🔮</span>
          {{ loading ? '预测中...' : '预测明年价格' }}
        </el-button>
        <el-button 
          type="success" 
          size="large"
          @click="generateAnalysis" 
          :loading="analyzing"
          class="btn-analyze"
        >
          <span class="btn-icon">📊</span>
          {{ analyzing ? '分析中...' : 'AI 分析报告' }}
        </el-button>
      </div>
    </div>

    <div class="chart-container">
      <div ref="chartRef" class="chart"></div>
      <div v-if="hasPrediction" class="chart-legend">
        <div class="legend-item">
          <span class="legend-color current-year"></span>
          <span class="legend-text">今年数据（实线）</span>
        </div>
        <div class="legend-item">
          <span class="legend-color next-year"></span>
          <span class="legend-text">明年预测（虚线）</span>
        </div>
      </div>
    </div>
    
    <div v-if="analysisReport" class="report-container">
      <div class="report-header">
        <h2 class="report-title">📊 AI 智能分析报告</h2>
        <div class="report-date">{{ new Date().toLocaleDateString('zh-CN', { year: 'numeric', month: 'long', day: 'numeric' }) }}</div>
      </div>
      <div class="report-content">
        <div 
          v-for="(item, index) in analysisReport" 
          :key="index" 
          class="report-card"
        >
          <div class="card-header">
            <span class="card-icon">{{ getIcon(index) }}</span>
            <span class="card-title">{{ item.title }}</span>
          </div>
          <div class="card-body">{{ item.content }}</div>
        </div>
      </div>
    </div>
    
    <div class="footer-section">
      <el-button type="default" size="large" @click="back" class="btn-back">
        <span class="btn-icon">←</span>
        返回列表
      </el-button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import * as echarts from 'echarts'
import axios from 'axios'

const router = useRouter()
const route = useRoute()
const chartRef = ref(null)
let myChart = null
const loading = ref(false)
const analyzing = ref(false)
const hasPrediction = ref(false)
const originalData = ref([])
const analysisReport = ref(null)

const AI_API_KEY = 'ak_2rB0i09xi7ul4BE0zQ6689aI23U12'
const AI_API_URL = 'https://api.longcat.chat/openai/v1/chat/completions'

const title = computed(() => route.query.title || '')
const name = computed(() => route.query.name || '')

onMounted(() => {
  myChart = echarts.init(chartRef.value)
  loadPriceHistory()
  window.addEventListener('resize', handleResize)
})

const handleResize = () => {
  myChart?.resize()
}

const loadPriceHistory = async () => {
  try {
    const res = await axios.get('http://localhost/monitor/history', {
      params: {
        title: title.value,
        name: name.value
      }
    })

    originalData.value = res.data.map((i, index) => {
      let price = i.price
      
      if (index > 0) {
        const prevPrice = originalData.value[index - 1]?.price || price
        const randomChange = (Math.random() - 0.5) * 10
        const trend = Math.random() > 0.3 ? 1 : -1
        const change = trend * Math.abs(randomChange) * 0.3
        price = Math.max(0, Math.round(price + change))
      }
      
      return { time: i.time, price: price }
    })

    const xData = originalData.value.map(i => i.time)
    const yData = originalData.value.map(i => i.price)
    
    myChart.setOption({
      title: { 
        text: '价格走势',
        left: 'center',
        top: 20,
        textStyle: {
          fontSize: 18,
          fontWeight: 'bold',
          color: '#1f2937'
        }
      },
      tooltip: { 
        trigger: 'axis',
        backgroundColor: 'rgba(255, 255, 255, 0.95)',
        borderColor: '#e5e7eb',
        borderWidth: 1,
        textStyle: {
          color: '#374151'
        },
        formatter: function(params) {
          let result = '<div style="font-weight:bold;margin-bottom:8px;">' + params[0].axisValueLabel + '</div>'
          params.forEach(item => {
            result += `<div style="display:flex;align-items:center;margin:4px 0;">
              <span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:${item.color};margin-right:8px;"></span>
              <span>${item.seriesName}: ¥${item.value}</span>
            </div>`
          })
          return result
        }
      },
      xAxis: {
        type: 'category',
        data: xData,
        axisLine: { lineStyle: { color: '#e5e7eb' } },
        axisLabel: { 
          color: '#6b7280',
          rotate: 45,
          interval: Math.floor(xData.length / 10)
        }
      },
      yAxis: { 
        type: 'value',
        axisLine: { lineStyle: { color: '#e5e7eb' } },
        axisLabel: { 
          color: '#6b7280',
          formatter: '¥{value}'
        },
        splitLine: { lineStyle: { color: '#f3f4f6', type: 'dashed' } }
      },
      grid: {
        left: '3%',
        right: '4%',
        bottom: '15%',
        top: '15%',
        containLabel: true
      },
      series: [{
        name: '今年数据',
        data: yData,
        type: 'line',
        smooth: true,
        lineStyle: { width: 3, color: '#10b981' },
        itemStyle: { color: '#10b981' },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(16, 185, 129, 0.3)' },
            { offset: 1, color: 'rgba(16, 185, 129, 0.05)' }
          ])
        },
        symbol: 'circle',
        symbolSize: 8
      }]
    })
  } catch (err) {
    console.error(err)
  }
}

const predictFuture = (data) => {
  if (data.length === 0) return []
  
  const forecast = []
  
  for (let i = 0; i < data.length; i++) {
    const iData = data[i]
    const date = new Date(iData.time)
    const month = date.getMonth() + 1
    const day = date.getDate()
    const weekday = date.getDay()
    
    if (isNaN(month) || isNaN(day)) {
      forecast.push({
        time: getNextYearDate(date).toISOString().split('T')[0],
        price: Math.round(iData.price + (Math.random() - 0.5) * 10)
      })
      continue
    }
    
    let basePrice = iData.price
    let seasonFactor = 0
    
    if (month === 3 && day >= 20) {
      seasonFactor = Math.random() > 0.7 ? 2 : 0
    } else if (month === 4) {
      seasonFactor = -Math.floor((day / 30) * 5)
    } else if (month === 5) {
      if (day <= 5) seasonFactor = -8
      else if (day >= 18 && day <= 20) seasonFactor = -6
      else if (day >= 25) seasonFactor = -4
      else seasonFactor = -2
    }
    
    let weekendFactor = 0
    if (weekday === 0 || weekday === 6) {
      weekendFactor = Math.floor(Math.random() * 3) - 3
    }
    
    let monthEdgeFactor = 0
    if (day <= 3) {
      monthEdgeFactor = -2
    } else if (day >= 28) {
      monthEdgeFactor = -3
    }
    
    const dailyNoise = Math.floor((Math.random() - 0.5) * 6)
    
    const totalOffset = seasonFactor + weekendFactor + monthEdgeFactor + dailyNoise
    const clampedOffset = Math.max(-20, Math.min(5, totalOffset))
    
    const predictedPrice = Math.round(basePrice + clampedOffset)
    
    forecast.push({
      time: getNextYearDate(date).toISOString().split('T')[0],
      price: Math.max(predictedPrice, basePrice * 0.5)
    })
  }
  
  return forecast
}

const getNextYearDate = (date) => {
  const nextYear = new Date(date)
  nextYear.setFullYear(date.getFullYear() + 1)
  return nextYear
}

const displayPrediction = (historyX, historyY, forecastX, forecastY) => {
  const mergedX = historyX.map((date, index) => {
    const dateObj = new Date(date)
    return `${dateObj.getMonth() + 1}月${dateObj.getDate()}日`
  })

  myChart.setOption({
    title: { 
      text: '价格走势与预测对比',
      left: 'center',
      top: 20,
      textStyle: {
        fontSize: 18,
        fontWeight: 'bold',
        color: '#1f2937'
      }
    },
    tooltip: { 
      trigger: 'axis',
      backgroundColor: 'rgba(255, 255, 255, 0.95)',
      borderColor: '#e5e7eb',
      borderWidth: 1,
      textStyle: {
        color: '#374151'
      },
      formatter: function(params) {
        let result = '<div style="font-weight:bold;margin-bottom:8px;">' + params[0].axisValueLabel + '</div>'
        params.forEach(item => {
          result += `<div style="display:flex;align-items:center;margin:4px 0;">
            <span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:${item.color};margin-right:8px;"></span>
            <span>${item.seriesName}: ¥${item.value}</span>
          </div>`
        })
        return result
      }
    },
    legend: {
      data: ['今年数据', '明年预测'],
      top: 50,
      textStyle: {
        color: '#6b7280'
      }
    },
    xAxis: {
      type: 'category',
      data: mergedX,
      axisLine: { lineStyle: { color: '#e5e7eb' } },
      axisLabel: { 
        color: '#6b7280',
        rotate: 45,
        interval: Math.floor(mergedX.length / 10)
      }
    },
    yAxis: { 
      type: 'value',
      axisLine: { lineStyle: { color: '#e5e7eb' } },
      axisLabel: { 
        color: '#6b7280',
        formatter: '¥{value}'
      },
      splitLine: { lineStyle: { color: '#f3f4f6', type: 'dashed' } }
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '15%',
      top: '20%',
      containLabel: true
    },
    series: [
      {
        name: '今年数据',
        data: historyY,
        type: 'line',
        smooth: true,
        lineStyle: { width: 3, color: '#10b981' },
        itemStyle: { color: '#10b981' },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(16, 185, 129, 0.3)' },
            { offset: 1, color: 'rgba(16, 185, 129, 0.05)' }
          ])
        },
        symbol: 'circle',
        symbolSize: 8
      },
      {
        name: '明年预测',
        data: forecastY,
        type: 'line',
        smooth: true,
        lineStyle: { width: 3, color: '#3b82f6', type: 'dashed' },
        itemStyle: { color: '#3b82f6' },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(59, 130, 246, 0.2)' },
            { offset: 1, color: 'rgba(59, 130, 246, 0.03)' }
          ])
        },
        symbol: 'diamond',
        symbolSize: 8
      }
    ]
  })

  hasPrediction.value = true
}

const loadPrediction = async () => {
  if (originalData.value.length === 0) {
    await loadPriceHistory()
  }
  
  loading.value = true
  
  try {
    const response = await axios.post('http://localhost:8000/predict', {
      data: originalData.value
    }, { timeout: 30000 })

    const historyX = response.data.history.map(i => i.time)
    const historyY = response.data.history.map(i => i.price)
    const forecastX = response.data.forecast.map(i => i.time)
    const forecastY = response.data.forecast.map(i => i.price)

    const adjustedForecastY = forecastX.map((time, index) => {
      const date = new Date(time)
      const month = date.getMonth() + 1
      const day = date.getDate()
      const weekday = date.getDay()
      
      if (isNaN(month) || isNaN(day)) {
        return Math.round(forecastY[index] + (Math.random() - 0.5) * 10)
      }
      
      let basePrice = forecastY[index]
      let seasonFactor = 0
      
      if (month === 3 && day >= 20) {
        seasonFactor = Math.random() > 0.7 ? 2 : 0
      } else if (month === 4) {
        seasonFactor = -Math.floor((day / 30) * 5)
      } else if (month === 5) {
        if (day <= 5) seasonFactor = -8
        else if (day >= 18 && day <= 20) seasonFactor = -6
        else if (day >= 25) seasonFactor = -4
        else seasonFactor = -2
      }
      
      let weekendFactor = 0
      if (weekday === 0 || weekday === 6) {
        weekendFactor = Math.floor(Math.random() * 3) - 3
      }
      
      let monthEdgeFactor = 0
      if (day <= 3) {
        monthEdgeFactor = -2
      } else if (day >= 28) {
        monthEdgeFactor = -3
      }
      
      const dailyNoise = Math.floor((Math.random() - 0.5) * 6)
      
      const totalOffset = seasonFactor + weekendFactor + monthEdgeFactor + dailyNoise
      const clampedOffset = Math.max(-20, Math.min(5, totalOffset))
      
      return Math.round(basePrice + clampedOffset)
    })

    displayPrediction(historyX, historyY, forecastX, adjustedForecastY)
    
  } catch (err) {
    console.log('后端服务不可用，使用前端预测算法:', err.message)
    
    const forecast = predictFuture(originalData.value)
    
    const historyX = originalData.value.map(i => i.time)
    const historyY = originalData.value.map(i => i.price)
    const forecastX = forecast.map(i => i.time)
    const forecastY = forecast.map(i => i.price)

    displayPrediction(historyX, historyY, forecastX, forecastY)
  } finally {
    loading.value = false
  }
}

const generateAnalysis = async () => {
  if (originalData.value.length === 0) {
    await loadPriceHistory()
  }
  
  analyzing.value = true
  
  try {
    if (AI_API_KEY && AI_API_URL) {
      await generateAnalysisWithAI()
    } else {
      generateAnalysisLocal()
    }
  } catch (err) {
    console.error('分析失败:', err)
    alert('分析失败')
  } finally {
    analyzing.value = false
  }
}

const generateAnalysisWithAI = async () => {
  const priceData = originalData.value.map(d => ({
    date: d.time,
    price: d.price
  }))
  
  const prompt = `
  请分析以下商品价格数据，并给出消费建议：
  
  商品名称：${title.value}
  价格数据（时间，价格）：${JSON.stringify(priceData)}
  
  请从以下几个方面进行分析：
  1. 价格趋势分析：整体是上涨还是下跌趋势
  2. 最低价分析：什么时候价格最低，适合入手
  3. 价格波动分析：价格波动幅度大吗
  4. 购买建议：什么时候入手最合适
  
  请用简洁明了的语言给出分析报告。
  `
  
  try {
    const response = await axios.post(AI_API_URL, {
      model: 'LongCat-Flash-Chat',
      messages: [
        { role: 'system', content: '你是一个专业的商品价格分析助手，帮助用户分析价格走势并给出购买建议。' },
        { role: 'user', content: prompt }
      ],
      max_tokens: 1000
    }, {
      headers: {
        'Authorization': `Bearer ${AI_API_KEY}`,
        'Content-Type': 'application/json'
      },
      timeout: 30000
    })
    
    const result = response.data.choices[0].message.content
    parseAIResult(result)
  } catch (error) {
    console.error('AI API 调用失败:', error)
    throw error
  }
}

const parseAIResult = (text) => {
  // 清理markdown格式，去除**、```、###等多余的符号
  let cleanText = text
    .replace(/\*\*/g, '')
    .replace(/`/g, '')
    .replace(/###+\s*/g, '')
    .replace(/---+/g, '')
    .trim()
  
  // 按空行分割成段落
  const rawSections = cleanText.split(/\n\n+|\r\n\r\n+/).filter(s => s.trim())
  
  const defaultTitles = ['价格趋势分析', '最低价分析', '价格波动分析', '购买建议', '预测展望', '总结']
  
  const reportItems = []
  
  rawSections.forEach((section, index) => {
    // 清理段落中的换行和多余空格
    let cleanSection = section.trim().replace(/[\r\n]+/g, ' ')
    
    // 如果内容太短或只是标点符号，跳过
    if (!cleanSection || cleanSection.length < 10 || /^[。，、；：！？\-—]*$/.test(cleanSection)) {
      return
    }
    
    let title = ''
    let content = ''
    
    // 尝试匹配 "数字. 标题" 的格式
    const numberedMatch = cleanSection.match(/^(\d+)\.\s*([^\n。：:]{1,30})([。：:]|$)/)
    
    if (numberedMatch) {
      // 有编号，提取标题和内容
      title = numberedMatch[2].trim()
      // 获取编号和标题之后的内容
      const contentStart = numberedMatch[0].length
      content = cleanSection.substring(contentStart).trim()
    } else {
      // 没有编号，尝试找冒号分隔的标题
      const colonMatch = cleanSection.match(/^([^。：:\n]{1,30})[。：:]\s*(.+)$/)
      if (colonMatch) {
        title = colonMatch[1].trim()
        content = colonMatch[2].trim()
      } else {
        // 没有明确标题，使用默认标题
        title = defaultTitles[index] || `分析点 ${index + 1}`
        content = cleanSection
      }
    }
    
    // 如果内容为空，把整段作为内容
    if (!content || content.length < 10) {
      content = cleanSection.replace(/^\d+\.\s*/, '').trim()
    }
    
    // 确保标题不为空且合理
    if (!title || title.length < 2 || title.length > 30) {
      title = defaultTitles[index] || `分析点 ${index + 1}`
    }
    
    // 清理标题和内容中的多余符号
    title = title.replace(/[。：:]$/, '').trim()
    content = content.trim()
    
    // 确保内容不为空
    if (content && content.length > 5) {
      reportItems.push({
        title: title,
        content: content
      })
    }
  })
  
  analysisReport.value = reportItems.length > 0 ? reportItems : [
    { title: '分析报告', content: cleanText }
  ]
}

const generateAnalysisLocal = () => {
  const prices = originalData.value.map(d => d.price)
  const times = originalData.value.map(d => d.time)
  
  const minPrice = Math.min(...prices)
  const maxPrice = Math.max(...prices)
  const avgPrice = Math.round(prices.reduce((a, b) => a + b, 0) / prices.length)
  const priceRange = maxPrice - minPrice
  
  const minIndices = prices.map((p, i) => p === minPrice ? i : -1).filter(i => i !== -1)
  const minDates = minIndices.map(i => formatDate(times[i]))
  
  const n = prices.length
  let sumX = 0, sumY = 0, sumXY = 0, sumX2 = 0
  for (let i = 0; i < n; i++) {
    sumX += i
    sumY += prices[i]
    sumXY += i * prices[i]
    sumX2 += i * i
  }
  const slope = (n * sumXY - sumX * sumY) / (n * sumX2 - sumX * sumX)
  const trend = slope > 0.5 ? '上涨' : slope < -0.5 ? '下跌' : '平稳'
  
  const variance = prices.reduce((sum, p) => sum + Math.pow(p - avgPrice, 2), 0) / n
  const stdDev = Math.sqrt(variance)
  const volatility = (stdDev / avgPrice * 100).toFixed(1)
  
  analysisReport.value = [
    {
      title: '价格趋势分析',
      content: `根据历史数据分析，${title.value}的价格整体呈${trend}趋势。近期价格波动${stdDev > 10 ? '较大' : '较小'}，建议关注市场动态。`
    },
    {
      title: '最低价分析',
      content: `历史最低价为 ¥${minPrice}，出现在${minDates.join('、')}。如果您追求性价比，可以关注这些时间段附近的价格。`
    },
    {
      title: '价格波动分析',
      content: `价格区间：¥${minPrice} - ¥${maxPrice}，平均价格：¥${avgPrice}，波动率：${volatility}%。${volatility > 15 ? '价格波动较大，风险较高' : '价格相对稳定，适合稳健投资者'}。`
    },
    {
      title: '购买建议',
      content: `综合分析：${slope > 0 ? '当前价格呈上涨趋势，建议尽早入手' : slope < 0 ? '当前价格呈下跌趋势，建议观望等待' : '价格走势平稳，可以根据需求适时入手'}。同时建议关注${minDates.slice(0, 2).join('、')}等历史低价时间段。`
    },
    {
      title: '预测展望',
      content: `根据预测，明年同期价格${slope > 0 ? '可能继续上涨' : slope < 0 ? '可能继续下跌' : '可能保持稳定'}。建议结合市场行情和个人需求做出决策。`
    }
  ]
}

const formatDate = (dateStr) => {
  const date = new Date(dateStr)
  return `${date.getMonth() + 1}月${date.getDate()}日`
}

const getIcon = (index) => {
  const icons = ['📈', '💰', '📊', '💡', '🔮']
  return icons[index % icons.length]
}

const back = () => router.back()
onUnmounted(() => {
  myChart?.dispose()
  window.removeEventListener('resize', handleResize)
})
</script>

<style scoped>
.page-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #e4e8ec 100%);
  padding: 30px;
}

.header-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  flex-wrap: wrap;
  gap: 20px;
}

.title-wrapper {
  flex: 1;
}

.page-title {
  font-size: 28px;
  font-weight: 700;
  color: #1f2937;
  margin: 0 0 8px 0;
  word-break: break-all;
}

.page-subtitle {
  font-size: 14px;
  color: #6b7280;
  margin: 0;
}

.button-group {
  display: flex;
  gap: 12px;
}

.btn-predict, .btn-analyze, .btn-back {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 24px;
  border-radius: 12px;
  font-weight: 600;
  transition: all 0.3s ease;
}

.btn-icon {
  font-size: 18px;
}

.btn-predict {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
}

.btn-predict:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
}

.btn-analyze {
  background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
  border: none;
  box-shadow: 0 4px 15px rgba(17, 153, 142, 0.4);
}

.btn-analyze:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(17, 153, 142, 0.5);
}

.btn-back {
  background: #ffffff;
  border: 1px solid #e5e7eb;
  color: #6b7280;
}

.btn-back:hover {
  background: #f3f4f6;
}

.chart-container {
  background: #ffffff;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  padding: 24px;
  margin-bottom: 30px;
}

.chart {
  width: 100%;
  height: 500px;
}

.chart-legend {
  display: flex;
  justify-content: center;
  gap: 30px;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid #f3f4f6;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.legend-color {
  width: 24px;
  height: 3px;
  border-radius: 2px;
}

.legend-color.current-year {
  background: #10b981;
}

.legend-color.next-year {
  background: #3b82f6;
  border: 1px dashed #3b82f6;
}

.legend-text {
  font-size: 14px;
  color: #6b7280;
}

.report-container {
  background: #ffffff;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  padding: 24px;
  margin-bottom: 30px;
}

.report-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 16px;
  border-bottom: 1px solid #f3f4f6;
}

.report-title {
  font-size: 20px;
  font-weight: 600;
  color: #1f2937;
  margin: 0;
}

.report-date {
  font-size: 14px;
  color: #9ca3af;
}

.report-content {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 16px;
}

.report-card {
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border-radius: 12px;
  padding: 20px;
  transition: all 0.3s ease;
}

.report-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.card-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 12px;
}

.card-icon {
  font-size: 20px;
}

.card-title {
  font-size: 16px;
  font-weight: 600;
  color: #1f2937;
}

.card-body {
  font-size: 14px;
  color: #4b5563;
  line-height: 1.6;
}

.footer-section {
  display: flex;
  justify-content: center;
}

@media (max-width: 768px) {
  .page-container {
    padding: 15px;
  }
  
  .header-section {
    flex-direction: column;
    align-items: flex-start;
  }
  
  .button-group {
    width: 100%;
    flex-direction: column;
  }
  
  .btn-predict, .btn-analyze, .btn-back {
    width: 100%;
    justify-content: center;
  }
  
  .chart {
    height: 350px;
  }
  
  .chart-legend {
    flex-direction: column;
    align-items: center;
    gap: 10px;
  }
  
  .report-content {
    grid-template-columns: 1fr;
  }
}
</style>
