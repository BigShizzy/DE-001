# full_data_ingest_unified.py
"""
Vanguard AI - Data Ingest Script
Collects raw historical daily OHLCV data for all US stocks,
combines them into ONE CSV with a 'symbol' column.
"""
import os
import pandas as pd
import yfinance as yf
import time

# ----------------------------
# CONFIG
# ----------------------------
RAW_DATA_DIR = "../data/raw"  # relative to src/ folder
os.makedirs(RAW_DATA_DIR, exist_ok=True)
UNIFIED_FILE = os.path.join(RAW_DATA_DIR, "US_stocks_raw.csv")

# ----------------------------
# FETCH SYMBOLS
# ----------------------------
sp500_url = "https://datahub.io/core/s-and-p-500-companies/r/constituents.csv"
symbols_df = pd.read_csv(sp500_url)
symbols = symbols_df['Symbol'].tolist()

# Fix symbols for Yahoo Finance format (BRK.B -> BRK-B, etc.)
def fix_symbol(symbol):
    return symbol.replace(".", "-").strip()

symbols = [fix_symbol(s) for s in symbols]
print(f"Found {len(symbols)} symbols after cleaning.")

# ----------------------------
# INGEST LOOP
# ----------------------------
all_data = []
for symbol in symbols:
    try:
        print(f"Downloading {symbol}...")
        data = yf.download(symbol, period="5y", interval="1d")
        if data.empty:
            print(f"WARNING: No data for {symbol}")
            continue
        data.reset_index(inplace=True)
        data['symbol'] = symbol  # add symbol column
        all_data.append(data)
        # Throttle requests to avoid blocking
        time.sleep(0.4)
    except Exception as e:
        print(f"ERROR downloading {symbol}: {e}")

# ----------------------------
# SAVE UNIFIED FILE
# ----------------------------
if all_data:
    combined = pd.concat(all_data, ignore_index=True)
    combined.rename(
        columns={
            "Date": "date",
            "Open": "open",
            "High": "high",
            "Low": "low",
            "Close": "close",
            "Adj Close": "adj_close",
            "Volume": "volume"
        },
        inplace=True
    )
    try:
        combined.to_csv(UNIFIED_FILE, index=False)
        print(f"Unified dataset saved: {UNIFIED_FILE} with {combined.shape[0]} rows")
    except PermissionError:
        print(f"Permission denied: Close the file {UNIFIED_FILE} if it is open and try again.")
    except Exception as e:
        print(f"Error saving file: {e}")
else:
    print("No data downloaded.")
