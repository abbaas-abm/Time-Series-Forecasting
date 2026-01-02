# Time Series Forecasting

### Project Overview
This project forecasts stock prices using Facebook's Prophet library on historical data fetched via yfinance. It trains on AAPL data from 2020-2023 and predicts 30 days ahead, with visualization. This demonstrates time series analysis and forecasting.

### Features
- Fetches real-time stock data.
- Fits Prophet model with daily seasonality.
- Generates and plots forecasts.
- Displays forecasted values.

### Requirements
- Python 3.6+
- Prophet (install via `pip install prophet`)
- yfinance (install via `pip install yfinance`)
- Pandas (install via `pip install pandas`)
- Matplotlib (install via `pip install matplotlib`)

### Installation
1. Clone the repository:
   ```
   git clone https://github.com/yourusername/time-series-forecasting.git
   cd time-series-forecasting
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
   (Create a `requirements.txt` with: `prophet`, `yfinance`, `pandas`, `matplotlib`.)

### Usage
Run the main script:
```
python main.py
```
- Downloads data, trains model, plots forecast, and prints tail of predictions.

Change stock ticker or dates in the script.

### How It Works
1. **Data Fetching**: yfinance downloads closing prices.
2. **Model Fitting**: Prophet with daily seasonality.
3. **Forecasting**: Extends dataframe by 30 days, predicts.
4. **Visualization**: Plots trend, seasonality, and confidence intervals.

### Example
Snippet for forecasting:

```python
future = model.make_future_dataframe(periods=30)
forecast = model.predict(future)
model.plot(forecast)
plt.title('AAPL Stock Price Forecast')
plt.show()
print(forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail())
```

**Sample Output** (Console, approximate):
```
           ds        yhat  yhat_lower  yhat_upper
1058 2023-01-27  148.2345   142.1234   154.3456
1059 2023-01-28  149.0123   143.4567   155.6789
...
1061 2023-01-30  150.7890   144.5678   156.9012
```

**Visualization Output**: Matplotlib plot showing historical data, forecast line, and uncertainty bands.

### Performance Notes
- Depends on market volatility; Prophet handles trends/seasonality well.
- Runtime: <1 minute.
- Improvements: Add holidays, external regressors, or multi-stock support.

### License
MIT License.

---