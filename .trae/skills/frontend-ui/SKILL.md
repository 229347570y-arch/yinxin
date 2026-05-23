---
name: "frontend-ui"
description: "前端UI开发规范。Invoke when working on Vue components, UI design, Element Plus usage, or ECharts charts."
---

# 前端 UI 开发规范

## 技术栈
- Vue 3 (Composition API)
- Element Plus
- ECharts 5
- Axios

## 页面结构

### 1. 登录/注册页面 (Login.vue, Register.vue)
- 全屏渐变背景
- 居中卡片容器
- 圆角输入框带图标
- 渐变色按钮

### 2. 监控列表页面 (MonitorList.vue)
- 页面头部: 标题 + 统计卡片
- 数据表格: 带斑马纹
- 迷你图表: 显示价格趋势
- 分页组件

### 3. 商品详情页面 (GoodsDetail.vue)
- 页面头部: 标题 + 操作按钮
- ECharts 折线图
- AI 分析报告卡片

## 颜色规范

### 主题色
- **主色**: `#667eea` (紫色渐变起点)
- **次色**: `#764ba2` (紫色渐变终点)
- **绿色**: `#10b981` (上涨/今年数据)
- **蓝色**: `#3b82f6` (预测数据)
- **红色**: `#ef4444` (下跌)

### 背景色
- **页面背景**: `linear-gradient(135deg, #f5f7fa 0%, #e4e8ec 100%)`
- **卡片背景**: `#ffffff`
- **表格斑马纹**: `#fafafa` / `#ffffff`

### 文字色
- **标题**: `#1f2937` (深灰)
- **正文**: `#4b5563` (中灰)
- **辅助文字**: `#6b7280` (浅灰)
- **占位文字**: `#9ca3af` (更浅灰)

## 字体规范
- 页面标题: 28px, font-weight: 700
- 卡片标题: 20px, font-weight: 600
- 正文: 14px, font-weight: 400
- 辅助文字: 12px

## 间距规范
- 页面内边距: 30px
- 卡片内边距: 24px
- 元素间距: 16px / 20px
- 圆角: 12px (小) / 16px (中) / 24px (大)

## 阴影规范
- **卡片阴影**: `0 4px 20px rgba(0, 0, 0, 0.08)`
- **按钮阴影**: `0 4px 15px rgba(102, 126, 234, 0.4)`
- **悬停阴影**: `0 6px 20px rgba(102, 126, 234, 0.5)`

## 按钮规范

### 主按钮 (预测按钮)
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
border: none;
border-radius: 12px;
padding: 12px 24px;
font-weight: 600;
box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
transition: all 0.3s ease;
```

### 次按钮
```css
background: #ffffff;
border: 1px solid #e5e7eb;
border-radius: 12px;
color: #6b7280;
```

### 悬停效果
```css
.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
}
```

## ECharts 图表规范

### 基础折线图
```javascript
{
  title: { text: '价格走势', left: 'center', top: 20 },
  tooltip: { trigger: 'axis' },
  xAxis: {
    type: 'category',
    axisLine: { lineStyle: { color: '#e5e7eb' } },
    axisLabel: { color: '#6b7280', rotate: 45 }
  },
  yAxis: {
    type: 'value',
    axisLine: { lineStyle: { color: '#e5e7eb' } },
    axisLabel: { color: '#6b7280', formatter: '¥{value}' },
    splitLine: { lineStyle: { color: '#f3f4f6', type: 'dashed' } }
  },
  series: [{
    type: 'line',
    smooth: true,
    lineStyle: { width: 3, color: '#10b981' },
    areaStyle: {
      color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
        { offset: 0, color: 'rgba(16, 185, 129, 0.3)' },
        { offset: 1, color: 'rgba(16, 185, 129, 0.05)' }
      ])
    }
  }]
}
```

### 预测线样式
```javascript
{
  lineStyle: { width: 3, color: '#3b82f6', type: 'dashed' },
  itemStyle: { color: '#3b82f6' },
  symbol: 'diamond',  // 菱形标记
  symbolSize: 8
}
```

## 响应式断点
- **桌面**: > 768px
- **平板/手机**: <= 768px

### 移动端适配
```css
@media (max-width: 768px) {
  .page-container { padding: 15px; }
  .button-group { flex-direction: column; }
  .chart { height: 350px; }
}
```

## 动画规范
- **过渡时长**: 0.3s
- **缓动函数**: ease
- **悬停变换**: translateY(-2px)
