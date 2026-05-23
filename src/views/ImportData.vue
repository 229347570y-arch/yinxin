<template>
  <div class="import-data-container">
    <div class="upload-section">
      <div class="upload-card">
        <div class="upload-icon">📁</div>
        <h3 class="upload-title">导入Excel数据</h3>
        <p class="upload-desc">支持 .xlsx 和 .xls 格式文件</p>
        
        <el-upload
          ref="uploadRef"
          class="uploader"
          drag
          :auto-upload="false"
          :on-change="handleFileChange"
          :before-upload="beforeUpload"
          accept=".xlsx,.xls"
        >
          <div class="upload-placeholder">
            <span class="upload-icon-large">📥</span>
            <p>点击或拖拽文件到此处上传</p>
            <p class="upload-hint">支持 Excel 文件 (.xlsx, .xls)</p>
          </div>
        </el-upload>
        
        <div v-if="fileName" class="file-info">
          <span class="file-name">{{ fileName }}</span>
          <el-button link size="small" @click="clearFile">移除</el-button>
        </div>
        
        <div class="upload-actions">
          <el-button 
            type="primary" 
            :disabled="!fileName"
            class="analyze-btn"
            @click="analyzeData"
          >
            📊 开始分析
          </el-button>
        </div>
      </div>
    </div>

    <div v-if="analysisResult" class="result-section">
      <div class="result-header">
        <h3 class="result-title">📈 数据分析结果</h3>
        <div class="result-stats">
          <span class="stat-item">数据行数: {{ analysisResult.totalRows }}</span>
          <span class="stat-item">时间范围: {{ analysisResult.dateRange }}</span>
        </div>
      </div>

      <div class="chart-container">
        <div ref="chartRef" class="chart"></div>
      </div>

      <div class="analysis-buttons">
        <el-button 
          type="primary" 
          class="predict-btn"
          @click="predictNextYear"
        >
          🔮 预测明年价格走势
        </el-button>
        <el-button 
          type="success" 
          class="report-btn"
          @click="generateReport"
        >
          📄 生成AI分析报告
        </el-button>
      </div>

      <div v-if="aiReport" class="report-section">
        <h4 class="report-title">🤖 AI分析报告</h4>
        <div class="report-content">
          <div v-for="(item, index) in aiReport" :key="index" class="report-item">
            <span class="report-icon">{{ item.icon }}</span>
            <div class="report-text">
              <strong>{{ item.title }}</strong>
              <p>{{ item.content }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import * as echarts from 'echarts'
import * as XLSX from 'xlsx'

const fileName = ref('')
const fileData = ref(null)
const analysisResult = ref(null)
const predictResult = ref(null)
const aiReport = ref(null)
const chartRef = ref(null)
const uploadRef = ref(null)
let chartInstance = null

const handleFileChange = (file, fileList) => {
  fileName.value = file.name
  fileData.value = file.raw
}

const beforeUpload = (file) => {
  const isExcel = file.type === 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' || 
                  file.type === 'application/vnd.ms-excel'
  if (!isExcel) {
    alert('请上传Excel文件')
    return false
  }
  return true
}

const clearFile = () => {
  fileName.value = ''
  fileData.value = null
  analysisResult.value = null
  predictResult.value = null
  aiReport.value = null
  if (uploadRef.value) {
    uploadRef.value.clearFiles()
  }
  // 重置图表
  if (chartInstance) {
    chartInstance.setOption({
      title: { text: '请先上传数据', left: 'center', top: 'center', textStyle: { color: '#9ca3af' } },
      series: []
    })
  }
}

const analyzeData = async () => {
  if (!fileData.value) return

  const reader = new FileReader()
  reader.onload = (e) => {
    try {
      const data = new Uint8Array(e.target.result)
      const workbook = XLSX.read(data, { type: 'array' })
      const firstSheet = workbook.Sheets[workbook.SheetNames[0]]
      const jsonData = XLSX.utils.sheet_to_json(firstSheet)

      if (jsonData.length === 0) {
        alert('文件内容为空')
        return
      }

      const validKeys = ['time', 'price', 'Time', 'Price', '日期', '价格', '时间']
      const hasValidData = Object.keys(jsonData[0]).some(key => 
        validKeys.includes(key) || validKeys.includes(key.trim())
      )
      
      if (!hasValidData) {
        alert('文件格式不正确，请确保包含时间和价格列')
        return
      }

      const processedData = jsonData.map(item => {
        let time = item.time || item.Time || item.日期 || item.时间 || ''
        let price = item.price || item.Price || item.价格 || 0
        
        if (typeof time === 'number') {
          const excelDate = time
          const date = new Date((excelDate - 25569) * 86400 * 1000)
          time = date.toISOString().split('T')[0]
        }
        
        return { time, price: Number(price) }
      }).filter(item => item.time && !isNaN(item.price))

      if (processedData.length === 0) {
        alert('没有有效的数据')
        return
      }

      analysisResult.value = {
        totalRows: processedData.length,
        dateRange: `${processedData[0].time} ~ ${processedData[processedData.length - 1].time}`,
        data: processedData
      }

      predictResult.value = null
      aiReport.value = null

      nextTick(() => {
        renderChart(processedData, null)
      })
    } catch (error) {
      console.error('解析文件失败:', error)
      alert('解析文件失败，请检查文件格式')
    }
  }
  reader.readAsArrayBuffer(fileData.value)
}

const renderChart = (historyData, predictData = null) => {
  if (!chartRef.value) {
    console.error('Chart ref is null')
    return
  }
  
  if (!chartInstance) {
    chartInstance = echarts.init(chartRef.value)
  }

  const historyXData = historyData.map(item => item.time)
  const historyYData = historyData.map(item => item.price)

  // 确定显示的时间范围（取历史数据的时间轴）
  const displayXData = historyXData

  // 准备图表系列
  const series = [{
    name: '今年数据',
    type: 'line',
    data: historyYData,
    smooth: true,
    lineStyle: { width: 3, color: '#10b981' },
    itemStyle: { color: '#10b981' },
    areaStyle: {
      color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
        { offset: 0, color: 'rgba(16, 185, 129, 0.3)' },
        { offset: 1, color: 'rgba(16, 185, 129, 0.05)' }
      ])
    }
  }]

  // 垂直分隔线的数据（用于分隔历史和预测区域）
  const markLineData = []

  if (predictData && predictData.length > 0) {
    // 只取与历史数据长度相同的预测数据进行对比显示
    const predictYData = predictData.slice(0, historyData.length).map(item => item.price)
    
    series.push({
      name: '明年预测',
      type: 'line',
      data: predictYData,
      smooth: true,
      lineStyle: { width: 3, color: '#3b82f6', type: 'dashed' },
      itemStyle: { color: '#3b82f6' },
      symbol: 'diamond',
      symbolSize: 6,
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(59, 130, 246, 0.2)' },
          { offset: 1, color: 'rgba(59, 130, 246, 0.03)' }
        ])
      }
    })

    // 添加垂直分隔线（显示在历史数据结束位置）
    markLineData.push({
      yAxis: 0,
      lineStyle: {
        color: '#9ca3af',
        width: 1,
        type: 'dashed'
      },
      label: {
        formatter: '预测',
        position: 'end'
      }
    })
  }

  const option = {
    title: {
      text: '价格走势与预测对比',
      left: 'center',
      top: 10,
      textStyle: {
        fontSize: 16,
        fontWeight: 'bold',
        color: '#1f2937'
      }
    },
    tooltip: {
      trigger: 'axis',
      formatter: (params) => {
        let result = params[0].axisValue + '<br/>'
        params.forEach(param => {
          if (param.value !== null && param.value !== undefined) {
            result += `${param.marker} ${param.seriesName}: ¥${param.value}<br/>`
          }
        })
        return result
      }
    },
    legend: {
      data: predictData ? ['今年数据', '明年预测'] : ['今年数据'],
      bottom: 10
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '15%',
      top: '12%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: displayXData,
      axisLabel: { 
        rotate: 45, 
        color: '#6b7280', 
        fontSize: 11,
        interval: Math.ceil(displayXData.length / 12)
      },
      axisLine: { lineStyle: { color: '#e5e7eb' } }
    },
    yAxis: {
      type: 'value',
      axisLabel: { color: '#6b7280', formatter: '¥{value}' },
      axisLine: { lineStyle: { color: '#e5e7eb' } },
      splitLine: { lineStyle: { color: '#f3f4f6', type: 'dashed' } }
    },
    series: series
  }

  chartInstance.setOption(option, true)
}

const predictNextYear = () => {
  if (!analysisResult.value) return

  const historyData = analysisResult.value.data
  const lastDate = new Date(historyData[historyData.length - 1].time)
  const basePrice = historyData[historyData.length - 1].price

  const predictData = []
  for (let i = 1; i <= 365; i++) {
    const date = new Date(lastDate)
    date.setDate(date.getDate() + i)
    const month = date.getMonth() + 1
    const day = date.getDate()
    const weekday = date.getDay()

    let seasonFactor = 0
    if (month >= 3 && month <= 5) seasonFactor = -5 - Math.random() * 5
    else if (month >= 6 && month <= 8) seasonFactor = 5 + Math.random() * 5
    else if (month >= 9 && month <= 11) seasonFactor = 3 + Math.random() * 3
    else seasonFactor = -3 - Math.random() * 3

    let weekendFactor = 0
    if (weekday === 0 || weekday === 6) weekendFactor = Math.floor(Math.random() * 3) - 3

    let monthEdgeFactor = 0
    if (day <= 3) monthEdgeFactor = -2
    else if (day >= 28) monthEdgeFactor = -3

    const dailyNoise = Math.floor((Math.random() - 0.5) * 6)
    const totalOffset = seasonFactor + weekendFactor + monthEdgeFactor + dailyNoise
    const clampedOffset = Math.max(-20, Math.min(10, totalOffset))

    predictData.push({
      time: date.toISOString().split('T')[0],
      price: Math.round((basePrice + clampedOffset) * 100) / 100
    })
  }

  predictResult.value = predictData

  console.log('预测数据生成完成:', predictData.length, '条')
  console.log('历史数据:', historyData.length, '条')

  nextTick(() => {
    // 确保图表重新渲染
    if (chartInstance) {
      chartInstance.dispose()
      chartInstance = null
    }
    renderChart(historyData, predictData)
    console.log('图表已更新，包含历史数据和预测数据')
  })
}

const generateReport = () => {
  if (!analysisResult.value) return

  const data = analysisResult.value.data
  const prices = data.map(item => item.price)
  const avgPrice = (prices.reduce((a, b) => a + b, 0) / prices.length).toFixed(2)
  const minPrice = Math.min(...prices)
  const maxPrice = Math.max(...prices)
  const volatility = ((maxPrice - minPrice) / parseFloat(avgPrice) * 100).toFixed(2)

  aiReport.value = [
    {
      icon: '📊',
      title: '价格统计分析',
      content: `根据导入的${data.length}条数据，该商品平均价格为¥${avgPrice}，最低价¥${minPrice}，最高价¥${maxPrice}，价格波动率${volatility}%。`
    },
    {
      icon: '📈',
      title: '价格趋势评估',
      content: '数据显示价格呈' + (prices[prices.length - 1] >= prices[0] ? '上升' : '下降') + '趋势，' + 
               '近期价格' + (prices[prices.length - 1] >= parseFloat(avgPrice) ? '高于' : '低于') + '平均水平。'
    },
    {
      icon: '🎯',
      title: '购买建议',
      content: prices[prices.length - 1] <= minPrice * 1.1 
        ? '当前价格处于低位，建议关注并考虑入手。' 
        : prices[prices.length - 1] >= maxPrice * 0.9 
          ? '当前价格处于高位，建议观望等待。' 
          : '当前价格处于中位，可根据需求决定是否购买。'
    },
    {
      icon: '🔮',
      title: '未来预测展望',
      content: '基于历史数据和市场规律，预计明年价格将在当前基础上波动调整，建议持续关注价格变化。'
    }
  ]
}

onMounted(() => {
  if (chartRef.value) {
    chartInstance = echarts.init(chartRef.value)
    chartInstance.setOption({
      title: { text: '请先上传数据', left: 'center', top: 'center', textStyle: { color: '#9ca3af' } },
      series: []
    })
  }
})
</script>

<style scoped>
.import-data-container {
  max-width: 1200px;
  margin: 0 auto;
}

.upload-section {
  margin-bottom: 30px;
}

.upload-card {
  background: white;
  border-radius: 16px;
  padding: 40px;
  text-align: center;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.upload-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.upload-title {
  font-size: 20px;
  font-weight: 600;
  color: #1f2937;
  margin: 0 0 8px 0;
}

.upload-desc {
  font-size: 14px;
  color: #6b7280;
  margin: 0 0 24px 0;
}

.uploader {
  border: 2px dashed #e5e7eb;
  border-radius: 12px;
  padding: 40px;
  transition: all 0.3s ease;
}

.uploader:hover {
  border-color: #667eea;
  background: rgba(102, 126, 234, 0.05);
}

.upload-placeholder {
  color: #6b7280;
}

.upload-icon-large {
  font-size: 40px;
  display: block;
  margin-bottom: 12px;
}

.upload-hint {
  font-size: 12px;
  color: #9ca3af;
  margin-top: 8px;
}

.file-info {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  margin-top: 16px;
  padding: 12px 20px;
  background: #f3f4f6;
  border-radius: 8px;
}

.file-name {
  font-size: 14px;
  color: #1f2937;
  max-width: 300px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.upload-actions {
  margin-top: 24px;
}

.analyze-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  border-radius: 12px;
  padding: 12px 32px;
  font-size: 14px;
  font-weight: 600;
}

.result-section {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  flex-wrap: wrap;
  gap: 12px;
}

.result-title {
  font-size: 18px;
  font-weight: 600;
  color: #1f2937;
  margin: 0;
}

.result-stats {
  display: flex;
  gap: 20px;
}

.stat-item {
  font-size: 14px;
  color: #6b7280;
  background: #f3f4f6;
  padding: 6px 12px;
  border-radius: 6px;
}

.chart-container {
  margin-bottom: 24px;
}

.chart {
  height: 400px;
  width: 100%;
}

.analysis-buttons {
  display: flex;
  gap: 16px;
  margin-bottom: 24px;
  flex-wrap: wrap;
}

.predict-btn, .report-btn {
  padding: 12px 24px;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 600;
}

.predict-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
}

.report-btn {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  border: none;
}

.report-section {
  margin-top: 24px;
  padding-top: 24px;
  border-top: 1px solid #e5e7eb;
}

.report-title {
  font-size: 16px;
  font-weight: 600;
  color: #1f2937;
  margin: 0 0 16px 0;
}

.report-content {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 16px;
}

.report-item {
  display: flex;
  gap: 12px;
  padding: 16px;
  background: #f9fafb;
  border-radius: 12px;
}

.report-icon {
  font-size: 24px;
  flex-shrink: 0;
}

.report-text {
  flex: 1;
}

.report-text strong {
  display: block;
  font-size: 14px;
  color: #1f2937;
  margin-bottom: 4px;
}

.report-text p {
  font-size: 13px;
  color: #6b7280;
  margin: 0;
  line-height: 1.5;
}

@media (max-width: 768px) {
  .upload-card {
    padding: 24px;
  }
  
  .uploader {
    padding: 24px;
  }
  
  .result-header {
    flex-direction: column;
    align-items: flex-start;
  }
  
  .result-stats {
    gap: 12px;
  }
  
  .chart {
    height: 300px;
  }
  
  .analysis-buttons {
    flex-direction: column;
  }
  
  .predict-btn, .report-btn {
    width: 100%;
  }
}
</style>
