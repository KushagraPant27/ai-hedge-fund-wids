"""Week 1 tools: functions our agent can call instead of guessing."""
import yfinance as yf
from langchain_core.tools import tool
from yfinance import ticker


@tool
def get_price(ticker: str) -> dict:
    """Get the latest closing price and 1-month % change for an NSE stock.
    Use tickers like 'TCS.NS' or 'INFY.NS'."""
    hist = yf.Ticker(ticker).history(period="1mo")
    if hist.empty:
        return {"error": f"No data for {ticker}. Did you add .NS?"}
    last = float(hist["Close"].iloc[-1])
    first = float(hist["Close"].iloc[0])
    return {
        "ticker": ticker,
        "last_close": round(last, 2),
        "change_1m_pct": round((last / first - 1) * 100, 2),
    }


@tool
def get_ratios(ticker: str) -> dict:
    """Get key financial ratios for an NSE stock: P/E, profit margin and debt-to-equity."""
        # TODO (Week 1): use yf.Ticker(ticker).info and return a dict like
    # {"ticker": ..., "pe_ratio": ..., "profit_margin_pct": ..., "debt_to_equity": ...}
    # Hint: look for keys like 'trailingPE', 'profitMargins', 'debtToEquity'
    info = yf.Ticker(ticker).info
    pe_ratio=info.get("trailingPE")
    profit_margin_pct=info.get("profitMargins")
    debt_to_equity=info.get("debtToEquity")

    # Some keys can be missing, so handle that instead of crashing.
    return {
        "ticker": ticker,
        "pe_ratio": round(pe_ratio, 2) if isinstance(pe_ratio, (int, float)) else None,
        "profit_margin_pct": (
            round(profit_margin_pct * 100, 2)
            if isinstance(profit_margin_pct, (int, float))
            else None
        ),
        "debt_to_equity": (
            round(debt_to_equity, 2)
            if isinstance(debt_to_equity, (int, float))
            else None
        ),
    }


TOOLS = [get_price, get_ratios]
