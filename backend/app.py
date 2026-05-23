import sys
import os

lib_path = os.path.join(os.path.dirname(__file__), 'lib')
sys.path.insert(0, lib_path)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from prophet import Prophet
import pandas as pd
import numpy as np
from typing import List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有来源，生产环境应限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PriceData(BaseModel):
    time: str
    price: float

class PredictRequest(BaseModel):
    data: List[PriceData]

class LoginRequest(BaseModel):
    username: str
    password: str

# 模拟用户数据库
users = {
    "admin": "123456",
    "user": "password",
    "test": "123456"
}

@app.post("/user/login")
def login(request: LoginRequest):
    try:
        username = request.username
        password = request.password
        
        if username in users and users[username] == password:
            logger.info(f"用户 {username} 登录成功")
            return {"success": True, "message": "登录成功", "username": username}
        else:
            logger.warning(f"用户 {username} 登录失败，密码错误")
            return {"success": False, "message": "用户名或密码错误"}
    except Exception as e:
        logger.error(f"登录出错: {str(e)}", exc_info=True)
        return {"success": False, "message": "登录失败"}

@app.post("/predict")
def predict_future(request: PredictRequest):
    try:
        if len(request.data) == 0:
            return {"error": "No data provided"}

        logger.info(f"收到 {len(request.data)} 条价格数据")

        df = pd.DataFrame([{"ds": item.time, "y": item.price} for item in request.data])

        price_mean = df['y'].mean()
        price_min = df['y'].min()
        price_max = df['y'].max()
        price_std = df['y'].std()

        logger.info(f"价格统计 - 平均: {price_mean:.2f}, 最小: {price_min:.2f}, 最大: {price_max:.2f}")

        first_price = df['y'].iloc[0]
        last_price = df['y'].iloc[-1]
        overall_trend = (last_price - first_price) / first_price if first_price > 0 else 0

        logger.info(f"整体趋势: {overall_trend*100:.2f}%")

        use_prophet = False
        forecast_dict = {}

        if len(df) >= 10:
            try:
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
                logger.info("Prophet模型训练成功")

                last_date = pd.to_datetime(df['ds'].max())
                future_days = (last_date + pd.DateOffset(years=1) - last_date).days + 1
                future = model.make_future_dataframe(periods=future_days, freq='D')
                forecast = model.predict(future)

                forecast['ds_str'] = forecast['ds'].dt.strftime('%Y-%m-%d')
                forecast_dict = dict(zip(forecast['ds_str'], forecast['yhat']))

                prophet_min = forecast['yhat'].min()
                prophet_max = forecast['yhat'].max()

                logger.info(f"Prophet预测范围: 最小={prophet_min:.2f}, 最大={prophet_max:.2f}")

                # 注释掉合理范围检查，直接使用Prophet预测结果
                reasonable_min = price_mean * 0.7
                reasonable_max = price_mean * 1.5
                
                if reasonable_min <= prophet_min <= reasonable_max and reasonable_min <= prophet_max <= reasonable_max:
                    use_prophet = True
                    logger.info("Prophet预测结果合理，接受预测")
                else:
                    logger.info(f"Prophet预测超出合理范围 [{reasonable_min:.2f}, {reasonable_max:.2f}]，使用简单预测")
                    forecast_dict = {}
                
                use_prophet = True
                logger.info("直接使用Prophet预测结果（已关闭合理范围检查）")

            except Exception as prophet_error:
                logger.warning(f"Prophet模型训练/预测失败: {str(prophet_error)}")
                forecast_dict = {}
        else:
            logger.info(f"数据量不足({len(df)}条)，使用简单预测")

        forecast_result = []
        history_result = []

        for i, row in df.iterrows():
            current_date = pd.to_datetime(row['ds'])
            next_year_date = current_date + pd.DateOffset(years=1)
            next_year_date_str = next_year_date.strftime('%Y-%m-%d')

            base_price = row['y']

            if use_prophet and next_year_date_str in forecast_dict:
                prophet_pred = forecast_dict[next_year_date_str]
                predicted_price = prophet_pred
            else:
                trend_adjustment = min(max(overall_trend * 0.15, -0.1), 0.1)
                season_factor = 0

                month = current_date.month
                if month in [3, 4, 5]:
                    season_factor = -0.05
                elif month in [6, 7, 8]:
                    season_factor = 0.02
                elif month in [11, 12, 1]:
                    season_factor = 0.03

                random_noise = (np.random.rand() - 0.5) * 0.06
                predicted_price = base_price * (1 + trend_adjustment + season_factor + random_noise)

                predicted_price = max(predicted_price, price_min * 0.85)
                predicted_price = min(predicted_price, price_max * 1.2)

            predicted_price = round(predicted_price, 2)

            forecast_result.append({
                'time': next_year_date.strftime('%Y-%m-%d'),
                'price': predicted_price
            })

            history_result.append({
                'time': row['ds'],
                'price': round(row['y'], 2)
            })

        logger.info(f"预测完成，生成 {len(forecast_result)} 个预测点")
        logger.info(f"预测价格范围 - 最小: {min([p['price'] for p in forecast_result]):.2f}, 最大: {max([p['price'] for p in forecast_result]):.2f}")

        return {
            'history': history_result,
            'forecast': forecast_result
        }
    except Exception as e:
        logger.error(f"预测出错: {str(e)}", exc_info=True)
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)