import streamlit as st
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt

st.title("📈 Complete Stock Analysis")

# Input
symbol = st.text_input("Enter the stock symbol (Example: RELIANCE.NS, TCS.NS, AAPL)")

# Button
if st.button("Analyze Stock"):

    if symbol:
        try:
            # Get stock info
            stock = yf.Ticker(symbol)
            info = stock.info

            name = info.get("longName", "N/A")
            price = info.get("currentPrice")
            prev_close = info.get("previousClose")
            currency = info.get("currency")

            st.subheader(f"🏢 {name}")

            # Show metrics
            col1, col2 = st.columns(2)

            col1.metric("Current Price", f"{price} {currency}")

            if price and prev_close:
                change = price - prev_close
                percent = (change / prev_close) * 100

                col2.metric("Change", f"{change:.2f}", f"{percent:.2f}%")

            st.write("📊 Downloading historical data...")

            # Download data
            df = yf.download(symbol, period="12mo")

            df["7_day_MA"] = df["Close"].rolling(window=7).mean()
            df["30_day_MA"] = df["Close"].rolling(window=30).mean()

            # Plot
            fig, ax = plt.subplots(figsize=(10, 5))
            ax.plot(df["Close"], label="Daily Price")
            ax.plot(df["7_day_MA"], label="7 Day MA")
            ax.plot(df["30_day_MA"], label="30 Day MA")

            ax.set_title(f"{symbol} Stock Price Analysis")
            ax.set_xlabel("Date")
            ax.set_ylabel("Price")
            ax.legend()
            ax.grid(True)

            st.pyplot(fig)

        except:
            st.error("❌ Invalid stock symbol or network error")

    else:
        st.warning("⚠️ Please enter a stock symbol")
