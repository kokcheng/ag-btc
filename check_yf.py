import yfinance as yf
import pandas as pd

df = yf.download("BTC-USD", period="1d", interval="1d", progress=False)
print("Columns type:", type(df.columns))
print("Columns:", df.columns)
print("Head:", df.head())
