import yfinance as yf

df = yf.download("AAPL", start="2020-01-01", end="2025-08-07")

print(df)