import streamlit as st
import requests
import pandas as pd
import plotly.express as px

def main():
    st.header("XRP – XGBRegressor Prediction")

    st.markdown("""
    This dashboard shows **real XRP data** from CoinGecko  
    and the **next-day predicted HIGH price** from Amaan’s FastAPI model.
    """)

    # Fetch Historical Data from CoinGecko
    with st.spinner("Fetching recent XRP data..."):
        try:
            url = "https://api.coingecko.com/api/v3/coins/ripple/market_chart?vs_currency=usd&days=30"
            data = requests.get(url).json()

            prices = pd.DataFrame(data["prices"], columns=["timestamp", "price"])
            prices["Date"] = pd.to_datetime(prices["timestamp"], unit="ms")
            prices["price"] = prices["price"].astype(float)

            fig = px.line(
                prices, x="Date", y="price",
                title="XRP – Last 30 Days (USD)",
                labels={"price": "Price (USD)", "Date": "Date"}
            )
            fig.update_traces(line_color="#346AA9", line_width=2)  # XRP blue
            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Error fetching CoinGecko data: {e}")
            return

    # Call Amaan’s FastAPI
    with st.spinner("Calling FastAPI for next-day prediction..."):
        try:
            api_url = "https://at3api.onrender.com/predict/xrp"
            try:
                res = requests.get(api_url).json()
            except requests.exceptions.ReadTimeout:
                st.warning("API is waking up from Render’s sleep. Please retry in a few seconds.")
                st.stop()

            predicted = res.get("prediction_next_high")
            token = res.get("token", "XRP")
            model = res.get("model", "XGBRegressor")
            source = res.get("source", "Unknown source")
            features = res.get("n_features", "?")

            if predicted is not None:
                st.success(f"Predicted {token} HIGH (next day): **${predicted:,.2f} USD**")
                st.caption(f"Model: {model} | Features used: {features}")
            else:
                st.warning("No prediction value returned from API.")
        except Exception as e:
            st.error(f"FastAPI call failed: {e}")

    st.info("Data Source: CoinGecko | Model: XGBRegressor via FastAPI (Render)")
