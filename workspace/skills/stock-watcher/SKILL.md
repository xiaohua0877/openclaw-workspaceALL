---
name: stock-watcher
description: Manage and monitor a personal stock watchlist with support for adding, removing, listing stocks, and summarizing their recent performance. Supports A-shares via 10jqka.com.cn and US/HK stocks via Finnhub API.
---

# Stock Watcher Skill

This skill provides comprehensive stock watchlist management capabilities, allowing users to track their favorite stocks and get performance summaries.

## 数据源支持

### A 股市场 (同花顺)
- 数据来源: 10jqka.com.cn
- 支持沪深A股及科创板
- 提供实时行情、技术分析和资金流向

### 美股/港股市场 (Finnhub)
- 数据来源: finnhub.io API
- 支持全球主要市场（美股、港股、A股等）
- 提供实时报价、公司基本面、分析师估算
- **API Key 已配置**

## 自选股行情查看

当你要求查看自选股行情时，系统会直接显示以下信息：
- 每只股票的代码和名称
- 近期表现指标（涨跌幅等关键数据）
- 详细信息链接（可点击查看）

无需额外命令，直接为你呈现简洁明了的行情概览。

## 管理自选股

### 添加股票
使用股票代码（6位数字）添加到自选股：
- 例如：添加 600053 九鼎投资

### 删除股票  
通过股票代码删除自选股：
- 例如：删除 600053

### 查看自选股列表
显示当前所有自选股的完整列表

### 清空自选股列表
完全清空所有自选股

## 数据来源

### A 股市场
- **同花顺 (10jqka.com.cn)**: 主要数据源
- **股票页面**: `https://stockpage.10jqka.com.cn/{stock_code}/`
- 支持沪深A股及科创板市场
- 提供实时行情、技术分析和资金流向数据

### 美股/港股市场
- **Finnhub API**: 全球股票数据
- **API 文档**: `https://finnhub.io/docs/api`
- 支持美股、港股、A股（沪市/深市）
- 提供实时报价、公司信息、分析师估算

## Finnhub API 使用

### 查询美股/港股
```python
from scripts.finnhub_api import get_stock_quote, get_stock_profile, format_quote

# 获取美股报价
quote = get_stock_quote("AAPL")
profile = get_stock_profile("AAPL")
print(format_quote(quote, profile))

# 获取港股报价（格式: 股票代码.HK）
quote = get_stock_quote("0700.HK")  # 腾讯
```

### 支持的股票代码格式
- 美股: `AAPL`, `GOOGL`, `MSFT`
- 港股: `0700.HK`, `9988.HK`
- A股: `600519.SS`（沪市）, `000858.SZ`（深市）

## 自选股管理

### 文件格式
自选股存储在 `~/.clawdbot/stock_watcher/watchlist.txt`：
```
600053|九鼎投资
600018|上港集团
688785|恒运昌
```

### 支持操作
1. **添加股票**: 验证股票代码格式并添加到自选股
2. **删除股票**: 按股票代码精确匹配删除
3. **查看列表**: 显示当前自选股
4. **清空列表**: 完全清空自选股
5. **行情总结**: 获取所有股票的最新数据并提供简洁摘要

## 行情摘要特点

- 直接显示关键行情指标，无冗余信息
- 提供股票详情链接便于深入查看
- 自动处理网络错误和数据异常
- 合理控制请求频率（每秒1次）

## 注意事项

- **A股代码格式**: 使用6位数字代码（如 `600053`）
- **美股代码格式**: 使用字母代码（如 `AAPL`）
- **港股代码格式**: 使用数字.HK（如 `0700.HK`）
- **数据延迟**: 行情可能有1-3分钟延迟
- **网络依赖**: 需要网络连接获取实时数据
- **API 限制**: Finnhub 免费套餐每分钟 60 次调用

## 脚本说明

所有脚本都使用统一的配置文件 `config.py` 来管理存储路径和 API 密钥：
- `add_stock.py` - 添加股票到自选股
- `remove_stock.py` - 从自选股删除股票
- `list_stocks.py` - 列出所有自选股
- `clear_watchlist.py` - 清空自选股列表
- `summarize_performance.py` - 获取 A 股行情摘要（同花顺）
- `finnhub_api.py` - Finnhub API 辅助函数（美股/港股）