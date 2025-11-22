import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from data_loader import load_data

st.set_page_config(page_title="Bitcoin Dashboard", layout="wide")

st.title("Bitcoin Analysis Dashboard")

# Sidebar
st.sidebar.header("Settings")
ticker = st.sidebar.text_input("Ticker", value="BTC-USD")
interval = st.sidebar.selectbox("Interval", options=["1d", "1wk", "1mo"], index=0)

if st.sidebar.button("Refresh Data"):
    st.cache_data.clear()

# Load Data
with st.spinner("Loading data..."):
    try:
        df = load_data(ticker, interval)
    except Exception as e:
        st.error(f"Error loading data: {e}")
        st.stop()

if df.empty:
    st.warning("No data found.")
    st.stop()

# Date Range
min_date = df.index.min().date()
max_date = df.index.max().date()

start_date = st.sidebar.date_input("Start Date", value=min_date, min_value=min_date, max_value=max_date)
end_date = st.sidebar.date_input("End Date", value=max_date, min_value=min_date, max_value=max_date)

# Filter data based on date range
mask = (df.index.date >= start_date) & (df.index.date <= end_date)
filtered_df = df.loc[mask]

# Indicators
st.sidebar.subheader("Technical Indicators")
show_sma = st.sidebar.checkbox("Show SMA (20)", value=True)
show_ema = st.sidebar.checkbox("Show EMA (20)", value=False)

if show_sma:
    filtered_df['SMA_20'] = filtered_df['Close'].rolling(window=20).mean()
if show_ema:
    filtered_df['EMA_20'] = filtered_df['Close'].ewm(span=20, adjust=False).mean()

# Charts
fig = make_subplots(rows=2, cols=1, shared_xaxes=True, 
                    vertical_spacing=0.03, subplot_titles=(f'{ticker} Price', 'Volume'), 
                    row_width=[0.2, 0.7])

# Candlestick
fig.add_trace(go.Candlestick(x=filtered_df.index,
                open=filtered_df['Open'],
                high=filtered_df['High'],
                low=filtered_df['Low'],
                close=filtered_df['Close'], name='OHLC'), row=1, col=1)

# Moving Averages
if show_sma:
    fig.add_trace(go.Scatter(x=filtered_df.index, y=filtered_df['SMA_20'], line=dict(color='orange', width=1), name='SMA 20'), row=1, col=1)
if show_ema:
    fig.add_trace(go.Scatter(x=filtered_df.index, y=filtered_df['EMA_20'], line=dict(color='blue', width=1), name='EMA 20'), row=1, col=1)

# Volume
fig.add_trace(go.Bar(x=filtered_df.index, y=filtered_df['Volume'], name='Volume'), row=2, col=1)

fig.update_layout(xaxis_rangeslider_visible=False, height=800)
st.plotly_chart(fig)

# Raw Data
with st.expander("View Raw Data"):
    st.dataframe(filtered_df)
