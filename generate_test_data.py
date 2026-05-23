import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# 生成模拟价格数据
data = []
start_date = datetime(2024, 1, 1)
base_price = 100

for i in range(365):
    date = start_date + timedelta(days=i)
    # 添加一些季节性变化和随机波动
    seasonal_factor = 1 + (date.month - 6) * 0.02
    random_noise = (np.random.rand() - 0.5) * 10
    price = base_price * seasonal_factor + random_noise
    
    data.append({
        '时间': date.strftime('%Y-%m-%d'),
        '价格': round(price, 2)
    })

# 创建DataFrame
df = pd.DataFrame(data)

# 保存为Excel文件（使用xlsx格式）
output_path = 'test_price_data.xlsx'
df.to_excel(output_path, index=False, engine='openpyxl')

print(f"Excel文件已生成: {output_path}")
print(f"数据行数: {len(df)}")
print(f"价格范围: ¥{df['价格'].min():.2f} - ¥{df['价格'].max():.2f}")