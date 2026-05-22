import streamlit as st
import requests


st.set_page_config(page_title="Global Crypto Tracker", page_icon="🪙", layout="wide")
st.title("🪙 Global Crypto Tracker")
st.caption("Real-time cryptocurrency prices powered by CoinGecko API")


def get_crypto_prices():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "bitcoin,ethereum,binancecoin,ripple",
        "vs_currencies": "usd",
        "include_24hr_change": "true"
    }
    try:
        response = requests.get(url, params=params)
        return response.json()
    except Exception as e:
        st.error("Error fetching data from API")
        return {}


data = get_crypto_prices()

if data:
    
    col1, col2, col3, col4 = st.columns(4)
    
    
    cryptos = [
        {"name": "Bitcoin (BTC)", "id": "bitcoin", "col": col1},
        {"name": "Ethereum (ETH)", "id": "ethereum", "col": col2},
        {"name": "Binance Coin (BNB)", "id": "binancecoin", "col": col3},
        {"name": "Ripple (XRP)", "id": "ripple", "col": col4}
    ]
    
    for crypto in cryptos:
        c_id = crypto["id"]
        price = data.get(c_id, {}).get("usd", 0)
        change = data.get(c_id, {}).get("usd_24h_change", 0)
        
        with crypto["col"]:
             
            st.metric(
                label=crypto["name"], 
                value=f"${price:,.2f}", 
                delta=f"{change:.2f}%"
            )
else:
    st.warning("No data available. Please check your internet connection.")