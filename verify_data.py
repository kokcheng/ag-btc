from data_loader import load_data
import os

print("Starting verification...")
try:
    df = load_data()
    print(f"Data loaded. Shape: {df.shape}")
    print(df.head())
    print(df.tail())
    if os.path.exists("data/BTC-USD.csv"):
        print("File exists.")
    else:
        print("File does NOT exist.")
except Exception as e:
    print(f"Error: {e}")
