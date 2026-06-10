import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime

def main():
    st.header("Solana – Gradient Boosting Prediction")

    st.markdown("""
    This dashboard shows **real Solana data** from CoinGecko  
    and the **next-day predicted HIGH price** from Gowtham’s FastAPI model.
    """)

    # Fetch Prices
    with st.spinner("Fetching recent Solana data..."):
        try:
            url = "https://api.coingecko.com/api/v3/coins/solana/market_chart?vs_currency=usd&days=30"
            data = requests.get(url).json()

            prices = pd.DataFrame(data["prices"], columns=["timestamp", "price"])
            prices["Date"] = pd.to_datetime(prices["timestamp"], unit="ms")
            prices["price"] = prices["price"].astype(float)

            fig = px.line(
                prices, x="Date", y="price",
                title="Solana – Last 30 Days (USD)",
                labels={"price": "Price (USD)", "Date": "Date"}
            )
            fig.update_traces(line_color="#007bff", line_width=2)
            st.plotly_chart(fig, use_container_width=True)

    
            latest_data = prices.iloc[-1]
            latest_close = float(latest_data["price"])
            latest_high = float(prices["price"].tail(5).max())
            latest_low = float(prices["price"].tail(5).min())

        except Exception as e:
            st.error(f"Error fetching CoinGecko data: {e}")
            return

    now = datetime.utcnow()
    input_data = {
        "open": latest_close * 0.99,
        "high": latest_high,
        "close": latest_close,
        "low": latest_low,
        "year": now.year,
        "month": now.month,
        "day_of_week": now.weekday() + 1,
        "is_weekend": 1 if now.weekday() >= 5 else 0,
        "close_lag1": latest_close * 0.995,
        "volume_lag1": 90000.0,
        "rolling_close_mean_3": (latest_high + latest_low + latest_close) / 3,
        "rolling_volume_mean_3": 88000.0,
        "price_change_pct": 0.65,
        "volume_log": 10.9,
        "marketCap_log": 12.8
    }

    # Call API
    with st.spinner("Calling FastAPI for next-day prediction..."):
        try:
            api_url = "https://three6120-25sp-at3-group01-gowtham.onrender.com/predict/solana"
            try:
                res = requests.post(api_url, json=input_data).json()
            except requests.exceptions.ReadTimeout:
                st.warning("API is waking up from Render’s sleep. Please retry in a few seconds.")
                st.stop()

            predicted = res.get("prediction")
            token = res.get("token", "SOL")
            model_version = res.get("model_version", "v1")

            if predicted and predicted > 0:
                st.success(f"Predicted {token} HIGH (next day): **${predicted:,.2f} USD**")
            else:
                st.warning("Model returned an invalid prediction.")

            st.caption(f"Model version: {model_version}")

        except Exception as e:
            st.error(f"FastAPI call failed: {e}")

    st.info("Data Source: CoinGecko | Model: Gradient Boosting via FastAPI (Render)")
