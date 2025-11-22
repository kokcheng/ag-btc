# Bitcoin Analysis Dashboard

A Streamlit-based web application for analyzing Bitcoin (BTC-USD) price data. This dashboard provides interactive charts, technical indicators, and historical data visualization.

## Features

- **Interactive Charts**: Candlestick charts for price and bar charts for volume using Plotly.
- **Technical Indicators**: 
  - Simple Moving Average (SMA 20)
  - Exponential Moving Average (EMA 20)
- **Date Filtering**: Filter data by specific date ranges.
- **Interval Selection**: Choose between Daily (1d), Weekly (1wk), and Monthly (1mo) intervals.
- **Data Caching**: Efficient data loading with local caching to minimize API calls.
- **Raw Data View**: Inspect the underlying dataframe directly.

## Prerequisites

- Python 3.7+
- pip

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd ag-btc
   ```

2. Install the required dependencies:
   ```bash
   pip install streamlit pandas plotly yfinance
   ```

## Usage

1. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```

2. The application will open in your default web browser (usually at `http://localhost:8501`).

3. Use the sidebar to:
   - Change the ticker (default: BTC-USD)
   - Select the time interval
   - Refresh data
   - Adjust the date range
   - Toggle technical indicators

## Project Structure

- `app.py`: Main application file containing the Streamlit dashboard logic.
- `data_loader.py`: Handles data fetching from Yahoo Finance and local caching.
- `data/`: Directory where cached CSV data is stored.
- `check_yf.py` & `verify_data.py`: Utility scripts for data verification.

## Data Source

Historical price data is fetched from [Yahoo Finance](https://finance.yahoo.com/) using the `yfinance` library.
