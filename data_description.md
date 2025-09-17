Data Description

Dataset Overview

The dataset consists of U.S. stock market records with historical data covering multiple tickers (companies). The raw data contains both numerical and categorical features, with over 600,000 rows after cleaning.

Data Fields

Below is a general description of the main columns:
Date: The trading date (format: YYYY-MM-DD).
Ticker: The stock symbol (e.g., AAPL for Apple, MSFT for Microsoft).
Open: Opening price of the stock for that day.
High: Highest price of the stock during the trading day.
Low: Lowest price of the stock during the trading day.
Close: Closing price of the stock for that day.
Volume: Total number of shares traded.

Data Size

Raw data size: Several million rows.
Cleaned data size: 613,450 rows.
Missing values handled: 1,506,017,297 filled.
Duplicates removed: 0.

File Formats

Raw data: CSV files located in data/raw/.
Cleaned data: US_stocks_clean.csv stored in data/clean/.
Summary report: cleaning_summary.txt stored in data/clean/.