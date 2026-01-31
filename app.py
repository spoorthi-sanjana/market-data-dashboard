import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Market Data Dashboard", layout="wide")

st.title("📈 Market Data Analysis Dashboard")

stocks = st.multiselect(
    "Select companies",
    ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"],
    default=["AAPL"]
)

start_date = st.date_input("Start Date", pd.to_datetime("2023-01-01"))
end_date = st.date_input("End Date", pd.to_datetime("today"))

if stocks:
    for stock in stocks:
        data = yf.download(stock, start=start_date, end=end_date)

        st.subheader(f"{stock} Price Trend")

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=data.index,
            y=data["Close"],
            mode="lines",
            name="Close Price"
        ))

        fig.add_trace(go.Scatter(
            x=data.index,
            y=data["Close"].rolling(20).mean(),
            mode="lines",
            name="20-Day MA"
        ))

        fig.add_trace(go.Scatter(
            x=data.index,
            y=data["Close"].rolling(50).mean(),
            mode="lines",
            name="50-Day MA"
        ))

        fig.update_layout(
            xaxis_title="Date",
            yaxis_title="Price (USD)",
            height=500,
            yaxis=dict(fixedrange=False)
        )

        st.plotly_chart(fig, use_container_width=True)

        st.write("### Volume Traded")
        st.bar_chart(data["Volume"])
else:
    st.warning("Please select at least one stock.")
