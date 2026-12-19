import yfinance as yf

stock =yf.Ticker("TCS.NS")
print("Price:", stock.info.get("currentPrice"))
print("P/E Ratio:", stock.info.get("trailingPE"))
