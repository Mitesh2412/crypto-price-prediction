import streamlit as st
import sys, os

# Ensure Streamlit finds the students folder
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# Import all tabs
from students import mitesh_ethereum_tab, pranav_bitcoin_tab, gowtham_solana_tab, amaan_xrp_tab

# Streamlit page configuration
st.set_page_config(page_title="Crypto Dashboard - Group 21", layout="wide")

# Title and description
st.title("Group 21 – Cryptocurrency Dashboard")

st.markdown("""
This Streamlit app lets users view **historical data** and **model predictions**
for selected cryptocurrencies using data from APIs and deployed ML models.
""")

tabs = st.tabs(["Ethereum (Mitesh)", "Bitcoin (Pranav)", "XRP (Amaan)", "Solana (Gowtham)"])

with tabs[0]:
    mitesh_ethereum_tab.main()

with tabs[1]:
    pranav_bitcoin_tab.main()

with tabs[2]:
    amaan_xrp_tab.main()

with tabs[3]:
    gowtham_solana_tab.main()
