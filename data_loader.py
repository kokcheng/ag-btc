import yfinance as yf
import pandas as pd
import os
from datetime import datetime, timedelta

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "BTC-USD.csv")

def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def load_data(ticker="BTC-USD", interval="1d"):
    ensure_data_dir()
    
    # Heuristic to handle corrupted file or format changes
    if os.path.exists(DATA_FILE):
        try:
            df = pd.read_csv(DATA_FILE, index_col=0, parse_dates=True)
            if not isinstance(df.index, pd.DatetimeIndex):
                # If index is not datetime (e.g. string 'Ticker'), consider it corrupted
                print("Corrupted data file detected (index mismatch), deleting...")
                os.remove(DATA_FILE)
            elif 'Close' not in df.columns:
                 # If columns are messed up
                 print("Corrupted data file detected (columns mismatch), deleting...")
                 os.remove(DATA_FILE)
        except Exception as e:
            print(f"Error reading data file: {e}, deleting...")
            os.remove(DATA_FILE)

    if os.path.exists(DATA_FILE):
        # Load existing data
        try:
            df = pd.read_csv(DATA_FILE, index_col=0, parse_dates=True)
            df.index = pd.to_datetime(df.index, errors='coerce')
            df = df[df.index.notnull()]
            
            if df.empty:
                raise ValueError("Empty dataframe after loading")
                
            last_date = df.index[-1]
            
            # Fetch new data starting from the next day
            start_date = last_date + timedelta(days=1)
            start_date_str = start_date.strftime('%Y-%m-%d')
            
            new_data = yf.download(ticker, start=start_date_str, interval=interval, progress=False)
            
            # Handle MultiIndex columns if present
            if isinstance(new_data.columns, pd.MultiIndex):
                new_data.columns = new_data.columns.get_level_values(0)
                
            if not new_data.empty:
                # Ensure new data index is datetime
                new_data.index = pd.to_datetime(new_data.index)
                df = pd.concat([df, new_data])
                df = df[~df.index.duplicated(keep='last')]
                df.to_csv(DATA_FILE)
                
        except Exception as e:
            print(f"Error updating data: {e}")
            # If update fails, we still return what we have, or maybe we should re-fetch all if it's really bad?
            # For now, let's try to return df if it exists
            if 'df' not in locals() or df.empty:
                 # Fallback to full download
                 print("Falling back to full download")
                 os.remove(DATA_FILE)
                 return load_data(ticker, interval)
            
            
    else:
        # Fetch max history
        try:
            df = yf.download(ticker, period="max", interval=interval, progress=False)
            
            # Handle MultiIndex columns if present
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
                
            if not df.empty:
                df.to_csv(DATA_FILE)
        except Exception as e:
             print(f"Error downloading initial data: {e}")
             return pd.DataFrame() # Return empty DF on failure
            
    return df
