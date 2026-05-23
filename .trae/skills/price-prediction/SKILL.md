---
name: "price-prediction"
description: "价格预测模型规范。Invoke when user asks for price prediction, model training, or adjusting prediction algorithm."
---

# 价格预测模型规范

## 模型选择

### Prophet 模型（主要）
- 用于时间序列预测
- 需要 cmdstanpy 作为后端
- 版本要求: prophet>=1.3.0

### 安装命令
```bash
pip install --upgrade prophet
python -c "import cmdstanpy; cmdstanpy.install_cmdstan()"
```

## 数据格式

### Prophet 输入格式
```python
df = pd.DataFrame({
    'ds': ['2025-01-01', '2025-01-02'],  # 日期列
    'y': [100, 102]                         # 数值列
})
```

### API 请求格式
```json
{
  "data": [
    { "time": "2025-01-01", "price": 100 },
    { "time": "2025-01-02", "price": 102 }
  ]
}
```

## 预测流程

1. **数据验证**: 确保至少有2条数据
2. **模型训练**: Prophet.fit(df)
3. **生成未来日期**: make_future_dataframe(periods=future_days, freq='D')
4. **预测**: model.predict(future)
5. **结果校验**: 检查预测值是否在合理范围
6. **Fallback**: 预测异常时回退到简单趋势预测

## 异常处理

### Prophet 预测异常情况
- 数据量太少（< 10条）
- 数据趋势过于极端
- 季节性数据不完整

### 边界限制
```python
min_allowed = price_min * 0.9
max_allowed = price_max * 1.1

if prophet_pred < min_allowed or prophet_pred > max_allowed:
    # 回退到简单趋势预测
    expected_price = base_price * (1 + trend_factor)
    predicted_price = expected_price
```

## 前端预测算法

### 波动模型
当后端预测不可用或需要额外波动时使用:

```javascript
function predictFuturePrice(basePrice, date) {
  const month = date.getMonth() + 1;
  const day = date.getDate();
  const weekday = date.getDay();

  let seasonFactor = 0;
  if (month === 3 && day >= 20) seasonFactor = Math.random() > 0.7 ? 2 : 0;
  else if (month === 4) seasonFactor = -Math.floor((day / 30) * 5);
  else if (month === 5) {
    if (day <= 5) seasonFactor = -8;
    else if (day >= 18 && day <= 20) seasonFactor = -6;
    else if (day >= 25) seasonFactor = -4;
    else seasonFactor = -2;
  }

  let weekendFactor = 0;
  if (weekday === 0 || weekday === 6) {
    weekendFactor = Math.floor(Math.random() * 3) - 3;
  }

  let monthEdgeFactor = 0;
  if (day <= 3) monthEdgeFactor = -2;
  else if (day >= 28) monthEdgeFactor = -3;

  const dailyNoise = Math.floor((Math.random() - 0.5) * 6);
  const totalOffset = seasonFactor + weekendFactor + monthEdgeFactor + dailyNoise;
  const clampedOffset = Math.max(-20, Math.min(5, totalOffset));

  return Math.round(basePrice + clampedOffset);
}
```

### 波动范围
- 总波动限制: -20 ~ +5
- 季节因子: -8 ~ +2
- 周末因子: -3 ~ 0
- 月份边缘: -3 ~ -2
- 每日噪音: -3 ~ +3

## 预测目标
- 预测明年同日的价格
- 保持与今年相近的价格水平
- 波动在合理范围内（±10%）
