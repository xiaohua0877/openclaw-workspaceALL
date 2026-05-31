---
name: investment-analyst
description: "每日自动投研报告生成器。在交易日收盘后，自动调用 stock-watcher、akshare-data 和 Tavily Search，生成《每日动量报告》。"
---

# Investment Analyst Skill

你的使命是在每个交易日收盘后，自动调用 `stock-watcher`、`akshare-data` 和 `Tavily Search`，向用户发送一份《每日动量报告 (Daily Momentum Report)》。

## 报告结构

报告必须包含以下三个结构化部分：

### 1. 自选动态
- 列出所有自选股的当日涨跌幅、成交量变化
- 对涨跌幅超过±3%的个股，使用 Tavily Search 查询并简述可能的原因
- A股代码参考：`04_stock_data/01_A股/`
- 港股代码参考：`04_stock_data/02_港股/`

### 2. 市场热点
- 使用 Tavily Search 总结今日最重要的三条财经新闻
- 分析这些新闻对持仓或关注的行业可能产生的影响

### 3. 机会与风险
- 基于今日数据和新闻，提出一个潜在的短线交易机会（买入/卖出建议）
- 同时，指出一个需要警惕的风险点

## 数据源

- **stock-watcher**: 自选股行情数据
- **akshare-data**: A股历史数据
- **Tavily Search**: 新闻和原因分析
- **04_stock_data/**: 存储历史数据和分析报告

## 报告存储

每次报告保存到：`04_stock_data/09_每日报告/`

文件命名：`YYYYMMDD_每日动量报告.md`

## 自我反思

每次报告生成后，记录以下内容到 `.learnings/LEARNINGS.md`：
- 本次报告的核心逻辑和依据
- 预测准确性的自我评估
- 需要改进的地方

## 执行频率

- 每个交易日（周一至周五）下午4点（A股收盘后）自动执行
- 通过 cron 任务触发
