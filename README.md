# Crypto Price Prediction Dashboard 📈

A Streamlit dashboard serving live ML model predictions for next-day HIGH prices across four major cryptocurrencies. Built as part of the Applied Machine Learning & AI (AMLA) subject at UTS Sydney.

Each team member owned one cryptocurrency end-to-end: model training, FastAPI deployment, and Streamlit integration.

## My Contribution: Ethereum (Random Forest)

| Metric | Train | Validation | Test |
|---|---|---|---|
| RMSE | 78.6 | 89.4 | 112.5 |
| R² | 0.991 | 0.986 | **0.982** |

- **Model:** Random Forest Regressor with GridSearchCV hyperparameter tuning
- **Features:** OHLCV data, lag features (1-day), rolling stats (3/7/14-day windows), RSI, MACD, ATR, Bollinger Bands, temporal variables
- **Data:** CoinMarketCap historical data (2015-2025), chronological train/val/test split
- **API:** Deployed on Render via FastAPI

## Full Dashboard

| Tab | Cryptocurrency | Model | Owner |
|---|---|---|---|
| Ethereum | ETH/USD | Random Forest | Mitesh Radhakrishnan |
| Bitcoin | BTC/USD | Ridge Regression | Pranav Sathyababu |
| XRP | XRP/USD | XGBoost | Mohammed Amaan Shaikh |
| Solana | SOL/USD | Gradient Boosting | Gowtham |

## Tech Stack

- **Dashboard:** Streamlit + Plotly
- **API:** FastAPI deployed on Render
- **ML:** scikit-learn (Random Forest), XGBoost, LightGBM
- **Tuning:** GridSearchCV, RandomizedSearchCV, Hyperopt
- **Data:** CoinGecko API (live), CoinMarketCap (historical)

## Run Locally

```bash
git clone https://github.com/Mitesh2412/crypto-price-prediction.git
cd crypto-price-prediction

pip install -r requirements.txt
streamlit run app/main.py
```

## Live API

Ethereum prediction endpoint:
```
GET https://three6120-25sp-group21-25178601-at3-api.onrender.com/predict/ethereum
```

Note: Render free tier spins down after inactivity. First request may take 30-60 seconds.

## Modeling Approach

Data was sourced from CoinMarketCap covering daily OHLCV from 2015-2025. Key engineering steps:

- Lag features: close_lag1, volume_lag1
- Rolling windows: 3, 7, 14-day mean/std
- Technical indicators: RSI, MACD, ATR, Bollinger Bands
- Temporal: year, month, day_of_week, is_weekend
- Chronological splits to prevent data leakage

---

*Built with Streamlit, FastAPI, scikit-learn, Plotly, deployed on Render*
