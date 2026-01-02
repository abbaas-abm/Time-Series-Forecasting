import pandas as pd
from prophet import Prophet
import yfinance as yf
import matplotlib.pyplot as plt

# Download historical stock data (e.g., AAPL)
stock_data = yf.download('AAPL', start='2020-01-01', end='2023-01-01')
df = stock_data[['Close']].reset_index()
df.columns = ['ds', 'y']  # Prophet requires 'ds' and 'y'

# Train Prophet model
model = Prophet(daily_seasonality=True)
model.fit(df)

# Make future dataframe for forecasting
future = model.make_future_dataframe(periods=30)  # Forecast 30 days ahead

# Predict
forecast = model.predict(future)

# Plot
model.plot(forecast)
plt.title('AAPL Stock Price Forecast')
plt.show()

# Display last 5 forecasted values
print(forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail())