#!/usr/bin/env python3
"""
Finnhub API helper functions for stock-watcher skill.
Supports US stocks, HK stocks, and global markets.
"""
import sys
import requests
from config import FINNHUB_API_KEY, FINNHUB_BASE_URL

def get_stock_quote(symbol):
    """
    Get real-time stock quote from Finnhub.
    
    Args:
        symbol: Stock symbol (e.g., 'AAPL', '0005.HK', '600519.SS')
    
    Returns:
        dict: Stock quote data or None if error
    """
    url = f"{FINNHUB_BASE_URL}/quote"
    params = {
        "symbol": symbol,
        "token": FINNHUB_API_KEY
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # Finnhub returns c (current), d (change), dp (percent change),
        # h (high), l (low), o (open), pc (previous close), t (timestamp)
        if "c" in data and data["c"] > 0:
            return {
                "symbol": symbol,
                "current_price": data.get("c", 0),
                "change": data.get("d", 0),
                "change_percent": data.get("dp", 0),
                "high": data.get("h", 0),
                "low": data.get("l", 0),
                "open": data.get("o", 0),
                "previous_close": data.get("pc", 0),
                "timestamp": data.get("t", 0)
            }
        else:
            return None
            
    except Exception as e:
        print(f"Error fetching quote for {symbol}: {e}", file=sys.stderr)
        return None

def get_stock_profile(symbol):
    """
    Get company profile from Finnhub.
    
    Args:
        symbol: Stock symbol (e.g., 'AAPL')
    
    Returns:
        dict: Company profile data or None if error
    """
    url = f"{FINNHUB_BASE_URL}/stock/profile2"
    params = {
        "symbol": symbol,
        "token": FINNHUB_API_KEY
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data and "name" in data:
            return {
                "symbol": symbol,
                "name": data.get("name", ""),
                "exchange": data.get("exchange", ""),
                "currency": data.get("currency", ""),
                "country": data.get("country", ""),
                "industry": data.get("finnhubIndustry", ""),
                "ipo": data.get("ipo", ""),
                "market_cap": data.get("marketCapitalization", 0)
            }
        else:
            return None
            
    except Exception as e:
        print(f"Error fetching profile for {symbol}: {e}", file=sys.stderr)
        return None

def format_quote(quote_data, profile_data=None):
    """
    Format stock quote for display.
    
    Args:
        quote_data: Dict from get_stock_quote()
        profile_data: Optional dict from get_stock_profile()
    
    Returns:
        str: Formatted string
    """
    if not quote_data:
        return "❌ 无法获取数据"
    
    symbol = quote_data["symbol"]
    name = profile_data["name"] if profile_data else symbol
    currency = profile_data["currency"] if profile_data else "USD"
    
    change_emoji = "📈" if quote_data["change"] >= 0 else "📉"
    change_sign = "+" if quote_data["change"] >= 0 else ""
    
    lines = [
        f"**{name} ({symbol})**",
        f"💰 当前价格: {currency} {quote_data['current_price']:.2f}",
        f"{change_emoji} 涨跌: {change_sign}{quote_data['change']:.2f} ({change_sign}{quote_data['change_percent']:.2f}%)",
        f"📊 今日区间: {quote_data['low']:.2f} - {quote_data['high']:.2f}",
        f"🔔 开盘价: {quote_data['open']:.2f}",
        f"📌 昨收价: {quote_data['previous_close']:.2f}"
    ]
    
    if profile_data:
        if profile_data.get("exchange"):
            lines.append(f"🏦 交易所: {profile_data['exchange']}")
        if profile_data.get("industry"):
            lines.append(f"🏭 行业: {profile_data['industry']}")
    
    return "\n".join(lines)

if __name__ == "__main__":
    # Test the API
    print("Testing Finnhub API...\n")
    
    # Test AAPL
    quote = get_stock_quote("AAPL")
    profile = get_stock_profile("AAPL")
    print(format_quote(quote, profile))
