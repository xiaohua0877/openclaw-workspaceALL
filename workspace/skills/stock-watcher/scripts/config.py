#!/usr/bin/env python3
"""
Configuration for stock-watcher skill.
Centralized configuration to avoid path confusion.
"""
import os

# Standardized watchlist file path
WATCHLIST_DIR = os.path.expanduser("~/.clawdbot/stock_watcher")
WATCHLIST_FILE = os.path.join(WATCHLIST_DIR, "watchlist.txt")

# Finnhub API Configuration (for US/HK stocks)
FINNHUB_API_KEY = "d6ldd81r01qrq6i29lh0d6ldd81r01qrq6i29lhg"
FINNHUB_BASE_URL = "https://finnhub.io/api/v1"

# Ensure directory exists
os.makedirs(WATCHLIST_DIR, exist_ok=True)