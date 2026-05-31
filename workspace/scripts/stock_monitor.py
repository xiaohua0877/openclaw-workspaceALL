#!/usr/bin/env python3.12
"""
小米股票监控脚本 - 使用 curl_cffi 绕过反爬
"""
from curl_cffi import requests
import json

def get_stock_data():
    """获取A股实时行情"""
    url = "https://push2.eastmoney.com/api/qt/clist/get"
    params = {
        "pn": "1", "pz": "20", "po": "1", "np": "1",
        "ut": "bd1d9ddb04089700cf9c27f6f7426281",
        "fltt": "2", "invt": "2", "fid": "f3",
        "fs": "m:0+t:6,m:0+t:80,m:1+t:2,m:1+t:23,m:0+t:81+s:2048",
        "fields": "f2,f3,f4,f5,f6,f12,f14,f15,f16,f17"
    }
    r = requests.get(url, params=params, impersonate="chrome", timeout=15)
    data = r.json()
    
    print("=" * 60)
    print("📊 A股实时行情 TOP 20（按涨跌幅排序）")
    print("=" * 60)
    print(f"{'代码':<8} {'名称':<10} {'最新价':>8} {'涨跌幅':>8} {'涨跌额':>8}")
    print("-" * 60)
    
    for item in data["data"]["diff"]:
        code = item.get("f12", "")
        name = item.get("f14", "")
        price = item.get("f2", 0)
        change_pct = item.get("f3", 0)
        change = item.get("f4", 0)
        print(f"{code:<8} {name:<10} {price:>8.2f} {change_pct:>7.2f}% {change:>8.2f}")

def get_xiaomi_stock():
    """获取小米集团港股数据"""
    url = "https://push2.eastmoney.com/api/qt/stock/get"
    params = {
        "secid": "116.01810",  # 港股小米集团
        "ut": "fa5fd1943c7b386f172d6893dbfba10b",
        "fields": "f43,f44,f45,f46,f47,f48,f57,f58,f170,f171",
        "invt": "2", "fltt": "2"
    }
    try:
        r = requests.get(url, params=params, impersonate="chrome", timeout=15)
        data = r.json()
        if data.get("data"):
            d = data["data"]
            print("\n" + "=" * 60)
            print("🚗 小米集团 (01810.HK)")
            print("=" * 60)
            print(f"最新价: {d.get('f43', 'N/A')}")
            print(f"涨跌幅: {d.get('f170', 'N/A')}%")
            print(f"今开: {d.get('f46', 'N/A')}")
            print(f"昨收: {d.get('f171', 'N/A')}")
            print(f"最高: {d.get('f44', 'N/A')}")
            print(f"最低: {d.get('f45', 'N/A')}")
    except Exception as e:
        print(f"港股数据获取失败: {e}")

if __name__ == "__main__":
    get_stock_data()
    get_xiaomi_stock()
