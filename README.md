# Bitcoin Price Forecasting and Sentiment Analysis

ビットコイン価格予測および感情分析

Bitcoin price forecasts from three models (ARIMA, LSTM and Prophet), compared on the same data, together with the sentiment of crypto tweets, in a Streamlit dashboard.

## What it shows

- **Live price:** the current Bitcoin price from the CoinGecko API, cached for 5 minutes.
- **Price history:** daily Bitcoin prices with a trend chart.
- **Forecasts:** 30-day forecasts from ARIMA, LSTM and Prophet, each plotted against the actual price.
- **Sentiment:** tweets scored as positive, neutral or negative, with the distribution and the overall market mood.

## Run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/anandgowda2255w/Time-Series-Analysis.git
cd Time-Series-Analysis
pip install -r requirements.txt
streamlit run streamlit_app.py
```

The dashboard reads the forecasts from the CSV files in this repository, so it starts without training anything. Only the live price needs an internet connection.

## How it works

The notebook `Time_series_cyptocurrency.ipynb` does the analysis. The dashboard shows its saved results.

1. **Data:** daily prices for Bitcoin, Ethereum and BNB come from the CoinGecko API (`bitcoin_prices.csv`, `ethereum_prices.csv`, `binancecoin_prices.csv`).
2. **ARIMA:** a statistical model fitted to past prices, with order (5, 1, 0), forecasting 30 days (`arima_forecast.csv`).
3. **LSTM:** a two-layer neural network (TensorFlow/Keras) that reads the last 60 days, scaled to 0–1, and predicts the next day; repeated for 30 days (`lstm_forecast.csv`).
4. **Prophet:** Meta's model for trend and seasonality (`prophet_forecast.csv`).
5. **Comparison:** each model is scored with RMSE on the last 30 days.
6. **Sentiment:** tweets about crypto are scored with NLP (`crypto_sentiment.csv`) and merged with prices (`price_sentiment_merged.csv`).

The notebook also adds moving averages, a volatility forecast and a simple stop-loss rule (`bitcoin_prices_with_moving_avg.csv`, `volatility_forecast.csv`, `stop_loss_strategy.csv`), and exports `bitcoin_prices_for_powerbi.csv` for Power BI.

## Where things are

| File | Contents |
| --- | --- |
| `Time_series_cyptocurrency.ipynb` | Data download, models, evaluation and sentiment |
| `streamlit_app.py` | The dashboard |
| `app.py` | A minimal version of the dashboard (price trend only) |
| `*.csv` | Prices, forecasts and sentiment produced by the notebook |
| `scaler.pkl` | The scaler used by the LSTM |

## Limits

- The forecasts are saved results and are not refreshed when the dashboard runs. Re-run the notebook to update them.
- Crypto prices are very volatile; a 30-day forecast is a learning exercise, not a trading signal.
- The sentiment sample is small.

This project is for learning and isn't investment advice.
