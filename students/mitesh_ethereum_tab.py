import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime

def main():
    st.header("Ethereum – Random Forest Prediction")

    st.markdown("""
    This dashboard shows **real Ethereum data** from CoinGecko  
    and the **next-day predicted HIGH price** from Mitesh’s FastAPI model.
    """)

    # Fetch Historical Data
    with st.spinner("Fetching recent Ethereum data..."):
        try:
            url = "https://api.coingecko.com/api/v3/coins/ethereum/market_chart?vs_currency=usd&days=30"
            data = requests.get(url).json()

            prices = pd.DataFrame(data["prices"], columns=["timestamp", "price"])
            prices["Date"] = pd.to_datetime(prices["timestamp"], unit="ms")
            prices["price"] = prices["price"].astype(float)

            fig = px.line(
                prices, x="Date", y="price",
                title="Ethereum – Last 30 Days (USD)",
                labels={"price": "Price (USD)", "Date": "Date"}
            )
            fig.update_traces(line_color="#00cc96", line_width=2)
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
        "volume_lag1": 120000.0,
        "rolling_close_mean_3": (latest_high + latest_low + latest_close) / 3,
        "rolling_volume_mean_3": 115000.0,
        "price_change_pct": 0.75,
        "volume_log": 11.5,
        "marketCap_log": 13.2
    }

    # Call Mitesh’s FastAPI
    with st.spinner("Calling FastAPI for next-day prediction..."):
        try:
            api_url = "https://three6120-25sp-group21-25178601-at3-api.onrender.com/predict/ethereum"
            try:
                res = requests.get(api_url).json()
            except requests.exceptions.ReadTimeout:
                st.warning("API is waking up from Render’s sleep. Please retry in a few seconds.")
                st.stop()

            predicted = res.get("predicted_high_next_day")
            timestamp = res.get("timestamp")
            model = res.get("model", "Random Forest Regressor")
            token = res.get("token", "Ethereum")

            if predicted is not None:
                st.success(f"Predicted {token} HIGH (next day): **${predicted:,.2f} USD**")
                st.caption(f"Prediction time: {timestamp}")
            else:
                st.warning("No prediction value returned from API.")

        except Exception as e:
            st.error(f"FastAPI call failed: {e}")

    st.info("Data Source: CoinGecko | Model: Random Forest via FastAPI (Render)")
