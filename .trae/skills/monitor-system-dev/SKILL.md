---
name: "monitor-system-dev"
description: "商品价格监控系统开发规范。Invoke when developing this price monitoring system, including backend (FastAPI/Prophet) and frontend (Vue/ECharts)."
---

# 商品价格监控系统开发规范

## 项目概述
商品价格监控系统，用于追踪商品价格走势并预测未来价格。

## 技术栈
- **后端**: FastAPI + Prophet (时间序列预测) + Pandas
- **前端**: Vue 3 + Element Plus + ECharts
- **数据库**: 支持历史价格数据存储

## 目录结构
```
monitor/
├── backend/
│   ├── app.py          # FastAPI 主应用
│   ├── requirements.txt
│   └── lib/            # 第三方库
├── src/
│   ├── views/          # Vue 页面组件
│   │   ├── Login.vue
│   │   ├── Register.vue
│   │   ├── MonitorList.vue
│   │   └── GoodsDetail.vue
│   ├── components/
│   └── router/
└── index.html
```

## 预测模型规范

### Prophet 模型使用
```python
from prophet import Prophet

model = Prophet(
    yearly_seasonality=True,
    weekly_seasonality=True,
    daily_seasonality=False,
    seasonality_mode='additive',
    interval_width=0.95,
    changepoint_prior_scale=0.05,
    seasonality_prior_scale=10.0
)
model.fit(df)
```

### 预测结果处理
- Prophet 预测可能因数据量少而出现异常值
- 必须添加边界检查，确保预测值在合理范围内
- 建议边界: 历史最低价*0.9 ~ 历史最高价*1.1

### 前端预测波动算法
```javascript
// 季节因子
if (month === 3 && day >= 20) seasonFactor = Math.random() > 0.7 ? 2 : 0;
else if (month === 4) seasonFactor = -Math.floor((day / 30) * 5);
else if (month === 5) {
  if (day <= 5) seasonFactor = -8;
  else if (day >= 18 && day <= 20) seasonFactor = -6;
  else if (day >= 25) seasonFactor = -4;
  else seasonFactor = -2;
}

// 周末因子
if (weekday === 0 || weekday === 6) weekendFactor = Math.floor(Math.random() * 3) - 3;

// 月份边缘
if (day <= 3) monthEdgeFactor = -2;
else if (day >= 28) monthEdgeFactor = -3;

// 总波动限制
const totalOffset = seasonFactor + weekendFactor + monthEdgeFactor + dailyNoise;
const clampedOffset = Math.max(-20, Math.min(5, totalOffset));
```

## API 设计规范

### 预测接口
```
POST /predict
Body: { "data": [{ "time": "2025-01-01", "price": 100 }] }
Response: { "history": [...], "forecast": [...] }
```

### 历史数据接口
```
GET /monitor/history?title=xxx&name=xxx
```

### 列表接口
```
GET /monitor/list?page=1&size=10
```

## 前端组件规范

### GoodsDetail.vue
- 显示历史价格折线图（绿色实线）
- 显示预测价格折线图（蓝色虚线）
- 提供"预测明年价格"和"AI分析报告"按钮
- 使用 ECharts 渲染图表

### MonitorList.vue
- 表格显示商品列表
- 每行显示迷你价格趋势图
- 查看按钮跳转详情页

### 样式规范
- 使用渐变背景: `linear-gradient(135deg, #f5f7fa 0%, #e4e8ec 100%)`
- 卡片圆角: `border-radius: 16px`
- 按钮渐变: 紫色 `linear-gradient(135deg, #667eea 0%, #764ba2 100%)`
- 绿色 `#10b981` 用于上涨/今年数据
- 蓝色 `#3b82f6` 用于预测数据

## 依赖版本
- prophet==1.3.0 (升级以兼容 cmdstanpy)
- fastapi==0.115.0
- uvicorn==0.32.0
- pandas==2.2.3
- vue: 3.x
- element-plus
- echarts: 5.x
