## tools.py

from langchain_core.tools import tool
import yfinance as yf

@tool
def get_stock_financials(ticker: str) -> str:
    """
    Retrieves key financial data for a stock ticker.
    This includes market cap, P/E ratio, revenue, and net income.
    The ticker must be a valid stock symbol (e.g., AAPL for Apple).
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        financials = {
            "marketCap": info.get("marketCap"),
            "peRatio": info.get("trailingPE"),
            "totalRevenue": info.get("totalRevenue"),
            "netIncome": info.get("netIncome")
        }
        return str(financials)
    except Exception as e:
        return f"Error fetching financial data for {ticker}: {e}"


@tool
def get_stock_technical_data(ticker: str) -> str:
    """
    Retrieves key technical indicators for a stock ticker.
    This includes the 50-day and 200-day moving averages and the RSI.
    The ticker must be a valid stock symbol (e.g., GOOG for Alphabet).
    """
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1y")
        if hist.empty:
            return f"No historical data found for {ticker}."

        # Calculate moving averages
        ma_50 = hist['Close'].rolling(window=50).mean().iloc[-1]
        ma_200 = hist['Close'].rolling(window=200).mean().iloc[-1]

        # A simplified RSI calculation for demonstration
        delta = hist['Close'].diff()
        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)
        avg_gain = gain.ewm(com=13, adjust=False).mean()
        avg_loss = loss.ewm(com=13, adjust=False).mean()
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs)).iloc[-1]

        technical_data = {
            "ma_50": ma_50,
            "ma_200": ma_200,
            "rsi": rsi
        }
        return str(technical_data)
    except Exception as e:
        return f"Error fetching technical data for {ticker}: {e}"


tools_list = [get_stock_financials, get_stock_technical_data]