# Finnhub API 配置记录

**配置时间**: 2026-05-31 11:05 GMT+8  
**配置人**: Crestodian  
**影响范围**: stock-watcher 技能

---

## 配置内容

### API 密钥
- **服务**: Finnhub (finnhub.io)
- **API Key**: `d6ldd8…9lhg`
- **套餐**: 免费套餐
- **限制**: 每分钟 60 次调用

### 支持的市场
| 市场 | 代码格式 | 示例 |
|------|----------|------|
| 美股 | 字母代码 | AAPL, GOOGL, MSFT |
| 港股 | 数字.HK | 0700.HK, 9988.HK |
| A股沪市 | 数字.SS | 600519.SS, 601318.SS |
| A股深市 | 数字.SZ | 000858.SZ, 000001.SZ |

### 修改的文件
1. **config.py** - 添加了 FINNHUB_API_KEY 和 FINNHUB_BASE_URL
2. **finnhub_api.py** - 新建，Finnhub API 辅助函数
3. **SKILL.md** - 更新文档，添加 Finnhub 使用说明
4. **TOOLS.md** - 添加 Finnhub API 配置记录

### 验证结果
✅ API 密钥验证成功  
✅ 测试查询 AAPL 成功  
✅ 脚本正常运行  

### 使用示例
```python
from scripts.finnhub_api import get_stock_quote, get_stock_profile, format_quote

# 查询美股
quote = get_stock_quote("AAPL")
profile = get_stock_profile("AAPL")
print(format_quote(quote, profile))

# 查询港股
quote = get_stock_quote("0700.HK")
print(format_quote(quote))
```

### 与现有系统的配合
- **A 股为主**: 使用 stock-watcher（同花顺数据）
- **美股/港股为主**: 使用 Finnhub API
- **全球市场**: 两者结合使用

---

## 后续扩展建议

1. **添加股票到自选股**: 支持美股/港股代码格式
2. **行情摘要**: 扩展 summarize_performance.py 支持 Finnhub
3. **数据存储**: 将查询结果保存到 04_stock_data 目录
4. **定时监控**: 设置 cron 任务定期获取行情

---

**状态**: ✅ 已完成  
**验证时间**: 2026-05-31 11:10 GMT+8
