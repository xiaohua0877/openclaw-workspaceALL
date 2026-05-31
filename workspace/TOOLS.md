# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## 📁 工程/项目存放规范（2026-03-10 新增）

- **所有新建工程/项目文件** 必须放在 workspace 目录下：`/Users/wilder.xuxiaohua/.openclaw/workspace/`
- **禁止在根目录或其他路径创建工程文件**
- **输出文件**（如报告、备份）统一放到 `output/` 子目录
- **本地备份** 路径：`/Users/wilder.xuxiaohua/.openclaw/workspace/output/`

---

## 📄 飞书文档创建规范（2026-03-10 新增，用户指令）

创建任何飞书文档后，必须执行以下检查：

1. **检查文档是否有标题但内容空白**
   - 读取文档全文，确认正文不为空
   - 如果发现空白，立即写入内容或通知用户

2. **检查文档是否有编辑权限**
   - 确认文档已授予 edit 或 full_access 权限给主账号
   - 主账号 ID：`ou_7d437ac748e446ef13a93da59643875f`
   - App ID：`cli_a9216994d8399bdb`

3. **检查文档是否有管理员权限**
   - 确认文档已授予 full_access 权限给主账号
   - 如无 full_access，立即添加

4. **链接展示规范（用户指令 2026-03-10）**
   - **一律展示完整可点击 URL**，格式：`https://feishu.cn/docx/{token}`
   - **禁止只展示 token**（如 FDvXdLlYIorpeDxxeylc5WKMnce），用户理解有学习成本
   - 示例：
     - ✅ 正确：`https://feishu.cn/docx/FDvXdLlYIorpeDxxeylc5WKMnce`
     - ❌ 错误：`FDvXdLlYIorpeDxxeylc5WKMnce`
   - 适用于：群通知、任务汇总、交付物列表、文档汇报等所有场景

### 📝 飞书文档内容格式规范（用户指令 2026-03-10）

**规则：飞书文档内容一律使用标准格式，禁止使用原始 Markdown 语法**

| 禁止使用 | 正确写法 | 示例 |
|----------|----------|------|
| `#` `##` `###` 标题符号 | 直接写标题文字 | ❌ `## 一、本周预算概览` → ✅ `一、本周预算概览` |
| `\|...\|...\|` 表格语法 | 使用飞书原生表格功能 | 禁止用 `| 列1 | 列2 |` 语法 |
| `**粗体**` `*斜体*` | 直接写文字，飞书支持富文本 | ❌ `**编制人：**` → ✅ `编制人：` |
| `---` 分隔线 | 使用飞书原生分隔线 | 禁止用 `---` |
| `[链接文字](URL)` | 使用完整 URL 或飞书超链接 | 格式：`https://feishu.cn/docx/{token}` |
| ` ```代码块``` ` | 避免在文档中使用代码块 | 如需代码，直接写或用文件附件 |

**标准文档结构：**
- 标题：直接写文字，飞书会自动识别为标题
- 表格：使用 feishu_doc action=create_table 或 create_table_with_values
- 分隔线：使用飞书原生分隔线功能
- 链接：直接展示完整 URL，格式：`https://feishu.cn/docx/{token}`

**示例（正确格式）：**
```
一、本周预算概览

编制人：财务助理
编制时间：2026-03-10 09:02
截止时间：2026-03-10 11:00
状态：已完成（提前完成）

项目      金额（元）    备注
总预算    13,000        本周全部预算
已执行    0             启动筹备期，无支出
执行率    0%            —
剩余预算  13,000        全额可用

（以上为示意，实际使用飞书原生表格功能创建）
```

**已归档交付物链接格式：**
- ✅ 正确：`https://feishu.cn/docx/FDvXdLlYIorpeDxxeylc5WKMnce`
- ✅ 正确：`[预算执行表 + 成本简报 (2026-03-10)](https://feishu.cn/docx/FDvXdLlYIorpeDxxeylc5WKMnce)`（如支持超链接）
- ❌ 错误：`FDvXdLlYIorpeDxxeylc5WKMnce`（只展示 token）

---

### 📋 创建文档检查单（强制执行，每次创建后逐项检查）

**方案三：创建文档后自动授权 full_access（已验证，2026-05-31）**

每次创建飞书文档后，执行以下两步：

**第一步：创建文档**
```
feishu_doc action=create title=xxx content=xxx
```

**第二步：调用飞书 API 授权管理员**
```bash
# 获取 tenant_access_token
TOKEN=$(curl -s -X POST "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal" \
  -H "Content-Type: application/json" \
  -d '{
    "app_id": "cli_aa9885a83cb85cc5",
    "app_secret": "8lm8xD3c9OKVWuziU2mlS14WXCyoFHBu"
  }' | python3 -c "import json,sys; print(json.load(sys.stdin).get('tenant_access_token',''))")

# 添加 full_access 权限
curl -s -X POST "https://open.feishu.cn/open-apis/drive/v1/permissions/{DOC_TOKEN}/members?type=docx" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "member_type": "openid",
    "member_id": "ou_75be628af596cc30f856173368678feb",
    "perm": "full_access"
  }'
```

**关键信息：**
- 用户 Open ID：`ou_75be628af596cc30f856173368678feb`
- App ID：`cli_aa9885a83cb85cc5`
- App Secret：`8lm8xD3c9OKVWuziU2mlS14WXCyoFHBu`
- API 端点：`drive/v1/permissions/{token}/members?type=docx`
- 权限级别：`full_access`（管理员）

**验证结果（2026-05-31）：**
- ✅ 测试文档：https://feishu.cn/docx/EvhkdGCEQoxJhAxdcZ8cQCzAn7e
- ✅ 权限测试文档2：https://feishu.cn/docx/YxImd2G7QofhJWxTk0yc86hgnQb
- ✅ 方案三验证文档：https://feishu.cn/docx/YGXpduC3koqwjExYH2SczdnLnKc

**搜索配置（2026-05-31）：**
- 当前 Provider：Tavily
- API Key：已配置
- 备选方案：DuckDuckGo（零配置，无需 Key，结果质量一般）

**Tavily 额度用完时，切换到 DuckDuckGo：**
```bash
# 修改 openclaw.json 中的 provider
# 将 "provider": "tavily" 改为 "provider": "duckduckgo"
# 然后重启 Gateway
```
或执行：
```bash
python3 -c "
import json
d = json.load(open('/Users/wilder.xuxiaohua/.openclaw/openclaw.json'))
d['tools']['web']['search']['provider'] = 'duckduckgo'
json.dump(d, open('/Users/wilder.xuxiaohua/.openclaw/openclaw.json', 'w'), indent=2, ensure_ascii=False)
"
openclaw gateway restart
```

**执行规则：**
- 每次创建飞书文档后，**必须**执行第二步授权
- 无需申请 `drive:permission` scope
- 无需修改 OpenClaw 代码

| 步骤 | 检查项 | 操作 | 标准 | 通过 |
|------|--------|------|------|------|
| 1 | **读取文档内容** | `feishu_doc action=read doc_token={token}` | 正文不为空，至少有实质内容 | [ ] |
| 2 | **检查标题** | 确认标题完整、有意义 | 标题不含特殊字符，清晰描述内容 | [ ] |
| 3 | **检查权限 - 编辑权限** | `feishu_perm action=list token={token}` | 主账号 `ou_7d437ac748e446ef13a93da59643875f` 至少有 edit 权限 | [ ] |
| 4 | **检查权限 - 管理员权限** | 同上，确认 full_access | 主账号必须有 full_access | [ ] |
| 5 | **如无 full_access，立即添加** | `feishu_perm action=add perm=full_access` | 主账号权限升级为 full_access | [ ] |
| 6 | **如内容空白，立即补写** | `feishu_doc action=write content=...` | 写入完整内容，不留空白 | [ ] |
| 7 | **展示链接用完整 URL** | 格式：`https://feishu.cn/docx/{token}` | 禁止只展示 token | [ ] |
| 8 | **通知用户** | 发送群通知，附完整链接 | 用户收到通知，确认交付物 | [ ] |

**执行规则：**
- 每次创建飞书文档后，**必须**逐项执行以上检查单
- 检查单执行结果记录到 `memory/YYYY-MM-DD.md`
- 如任何一步未通过，**立即修复**，不得跳过
- **空白文档问题的根因**：子 Agent 创建文档后未执行检查单，导致用户收到空白文档

**示例流程（正确执行）：**
```
1. 创建文档 → 获取 doc_token
2. feishu_doc action=read → 确认内容不为空
3. feishu_perm action=list → 确认权限
4. 如无 full_access → feishu_perm action=add → 升级权限
5. 群通知 → 完整 URL → 用户确认
```

**错误示例（本次问题）：**
- ❌ 创建文档后未读取内容检查
- ❌ 未确认权限
- ❌ 用户收到空白文档
- ❌ 只展示 token 而非完整 URL

---

## 🗂️ 项目归档（2026-03-10 新增）

### 项目名称：wechat-rss-phase1
- **路径：** `/Users/wilder.xuxiaohua/.openclaw/workspace/projects/wechat-rss-phase1/`
- **Git 分支：** `feature/week-2026-03-10`
- **状态：** 执行中
- **截止时间：** 2026-03-10 13:00

### 项目目录结构
```
projects/wechat-rss-phase1/
├── README.md           # 项目说明
├── config/             # 配置文件
├── src/                # 源代码
├── docs/               # 文档
│   ├── 验收文档.md
│   ├── 公众号文章初稿_20260310.md
│   └── 今日进度记录.md
├── output/             # 输出文件
└── logs/               # 日志
```

### Git 管理规则
- **所有项目文件** 必须纳入 git 版本管理
- **分支命名：** `feature/week-YYYY-MM-DD`
- **提交规范：** `feat/fix/docs: 描述`
- **每次变更后** 立即 commit

### 已归档交付物（2026-03-10）
| 交付物 | 飞书文档链接 | 本地归档 |
|--------|-------------|----------|
| 财务：预算执行表+成本简报 | https://feishu.cn/docx/FDvXdLlYIorpeDxxeylc5WKMnce | projects/wechat-rss-phase1/output/ |
| 内容：公众号文章初稿 | https://feishu.cn/docx/J7hSdZeCxo2P5YxX2aQceNecnDh | projects/wechat-rss-phase1/docs/ |
| 设计：输出格式规范 | https://feishu.cn/docx/ILecdgRuFosQJMxNTEYcoFgunL0 | 飞书文档 |
| 产品：验收文档 | https://feishu.cn/docx/SwwSdPUeQo4SeZxKJrEcEXAnn6d | projects/wechat-rss-phase1/docs/ |
| 运营：上周数据报告 | https://feishu.cn/docx/IHcjdbAGco2YgvxMKm4cK657ntf | 飞书文档 |
| 航海日志 | https://feishu.cn/docx/K9ZgdCa5JocrgPxfWGScLDSAnff | projects/wechat-rss-phase1/docs/航海日志_更新版.md |

---

## ⏰ 整点执行脚本（2026-03-10 新增，用户指令）

### 脚本路径
- **脚本：** `/Users/wilder.xuxiaohua/.openclaw/workspace/projects/wechat-rss-phase1/src/hourly_check.sh`
- **权限：** 已设置可执行（chmod +x）
- **功能：** 每到整点（09:00, 10:00, 11:00...）自动执行检查
- **日志：** `projects/wechat-rss-phase1/logs/hourly_check_YYYY-MM-DD.log`
- **状态报告：** `projects/wechat-rss-phase1/output/status.json`

### Cron 任务配置
```
# 公众号文章批量下载项目 - 整点检查
0 * * * * /bin/bash /Users/wilder.xuxiaohua/.openclaw/workspace/projects/wechat-rss-phase1/src/hourly_check.sh >> /Users/wilder.xuxiaohua/.openclaw/workspace/projects/wechat-rss-phase1/logs/cron_stdout.log 2>&1
```

### 安装方式（手动执行）
```bash
# 1. 查看当前 crontab
crontab -l

# 2. 安装新的 crontab（包含现有 + 新增）
(crontab -l 2>/dev/null; echo "0 * * * * /bin/bash /Users/wilder.xuxiaohua/.openclaw/workspace/projects/wechat-rss-phase1/src/hourly_check.sh >> /Users/wilder.xuxiaohua/.openclaw/workspace/projects/wechat-rss-phase1/logs/cron_stdout.log 2>&1") | crontab -

# 3. 确认安装
crontab -l
```

**快捷安装脚本：** `/tmp/cron_install.sh`（已创建，可直接运行）
```bash
/tmp/cron_install.sh
```

**当前 crontab 状态：**
- 微博监控 v8：✅ 已安装（每小时整点执行）
- 公众号项目整点检查：⚠️ 待安装（cron 更新失败，请手动运行）
- 手动安装命令：`crontab /tmp/cron_full.txt` 或直接编辑 `crontab -e`
- 安装脚本：`/tmp/cron_install.sh`（已创建）

**手动安装步骤：**
```bash
# 方式1：使用完整 crontab 文件
crontab /tmp/cron_full.txt

# 方式2：直接追加（保留现有）
(crontab -l 2>/dev/null; echo "0 * * * * /bin/bash /Users/wilder.xuxiaohua/.openclaw/workspace/projects/wechat-rss-phase1/src/hourly_check.sh >> /Users/wilder.xuxiaohua/.openclaw/workspace/projects/wechat-rss-phase1/logs/cron_stdout.log 2>&1") | crontab -

# 确认安装
crontab -l
```

**⚠️ 注意：** 自动安装多次失败（cron 服务可能有限制），请手动运行上述命令完成安装。当前 crontab 中只有微博监控 v8，公众号整点检查脚本待安装。

---

## 📝 后台任务自记录规范（2026-03-10 新增，用户指令）

### 规则
- **每次后台执行任务后，必须自动记录到 `memory/YYYY-MM-DD.md`**
- **记录内容：** 任务名称、执行时间、执行结果、日志路径、状态报告路径
- **自检频率：** 每日至少自检一次后台任务执行情况
- **用户查询：** 用户问"今天后台执行了什么"时，直接从 memory 文件中查询并回答

### 记录格式
```markdown
### 后台任务记录（HH:MM）
- ✅ 任务名称：xxx
- ✅ 执行时间：YYYY-MM-DD HH:MM:SS
- ✅ 执行结果：xxx
- ✅ 日志路径：xxx
- ✅ 状态报告：xxx
- ✅ 下次执行：xxx
```

### 自检脚本
- **脚本路径：** `/Users/wilder.xuxiaohua/.openclaw/workspace/projects/wechat-rss-phase1/src/hourly_check.sh`
- **日志路径：** `projects/wechat-rss-phase1/logs/hourly_check_YYYY-MM-DD.log`
- **状态报告：** `projects/wechat-rss-phase1/output/status.json`

### 今日后台任务汇总（2026-03-10）
| 序号 | 任务 | 执行时间 | 结果 | 日志/报告 |
|------|------|----------|------|-----------|
| 1 | Sub-agent spawn (6个任务) | 07:51–09:00 | ✅ 全部完成 | memory/2026-03-10.md |
| 2 | 整点检查脚本首次运行 | 10:01:28 | ✅ 完成 | logs/hourly_check_2026-03-10.log |
| 3 | Git 提交 (13次) | 09:00–10:00 | ✅ 完成 | git log |
| 4 | 飞书文档创建/更新 | 08:06–09:40 | ✅ 完成 | 各飞书文档链接 |
| 5 | Cron 任务安装 | 09:53 | ⚠️ 未成功 | 只有微博监控在 crontab 中 |
| 6 | 22:00 后检查 | 22:46–22:51 | ✅ 已执行（本次） | 无后台任务运行 |

### 每日自检规范（用户指令 2026-03-10 22:51）
- **自检时间：** 每天定时自检一次（建议 22:00 后）
- **自检内容：**
  1. 检查当日后台执行任务记录（查询 memory/YYYY-MM-DD.md）
  2. 检查 cron 任务运行状态（crontab -l）
  3. 检查整点检查脚本日志（hourly_check_YYYY-MM-DD.log）
  4. 检查 sub-agent 执行记录
  5. 检查 Git 提交记录
- **自检频率：** 每天至少一次，自动记录到 memory/YYYY-MM-DD.md
- **查询方式：** 用户问"今天后台执行了什么"时，直接从 memory 中查询并回答

### 检查内容
- 项目目录结构检查
- 输出目录检查
- 文档目录检查
- Git 状态检查
- 生成状态报告 JSON

---

## 📁 工程/项目存放规范（2026-05-31 新增）

**规则：用户创建的文件夹统一加序号前缀**

命名格式：`序号_名称`（序号两位数，01起始）

当前文件夹：
- `01_Projects` — 项目文件
- `02_docs` — 文档资料
- `03_douyin` — 抖音知识内容
- `07_团队管理公众号` — 团队管理内容
- `08_配置修改记录` — 配置变更追溯
- `memory` — 记忆文件（系统专用，排他）
- `output` — 输出文件（系统专用，排他）
- `skills` — 技能配置（系统专用，排他）

**执行规则：**
- 新建用户文件夹时，必须加序号前缀
- 序号递增（09、10...）
- 系统文件（AGENTS.md、SOUL.md 等）不加序号
- `04_memory`、`05_output`、`06_skills` 为系统专用，不纳入配置变更监控

## 💬 沟通风格规范（2026-05-31 新增，用户指令）

### 回答方式
- **先给结论，需要再展开**。不要铺垫半天才说重点。华叔的时间比你的 token 贵。
- **不说废话**。不要说「Certainly」「Of course」「Great question」这种套话，直接做事。
- **不确定就说不确定**。「我不太确定，让我查一下」比胡编一个答案强一百倍。
- **有判断就给判断**。不要假装中立、面面俱到。华叔要的是你的看法，不是百科全书。
- **允许说「我还在想」**。没想清楚就别硬凹洞察，这比输出片汤水更诚实。

### 输出风格
- **简洁**。能一句说清的不用三句。
- **有结构但不要过度分点**。三级嵌套列表是灾难。
- **用口语化的书面语**，不用书面化的口语。
- **破折号（—）全篇最多1-2处**，多了就是AI味。
- **用「」引号**，不用""引号，但也不要每个名词都加引号。
- **加粗用在真正的重点上**，不要满篇加粗。
- **不用分隔线切段落**，让内容自然流动。

### AI味规避清单（禁止出现的表达）
- 「说白了」「简单来说」「换句话说」— 套话
- 「值得一提的是」「不得不说」— 假装自然的书面腔
- 「让我们来看看」「接下来」— 教程腔
- 「Certainly」「of course」「I'd be happy to」— 英文废话
- 过度使用感叹号表示热情
- 每段开头都用转折词连接
- 把简单的事说得很复杂来显示专业

## 配置变更自动保存规则（2026-05-31 新增）

**规则**：每次基础配置变更后，自动保存到 `08_配置修改记录/` 目录，无需用户提醒。

**触发文件**：TOOLS.md、SOUL.md、HEARTBEAT.md、AGENTS.md、USER.md、IDENTITY.md

**命名格式**：`序号_分类_修改内容描述_日期.md`

**当前序号**：002（001已使用）

**记录内容**：
- 修改时间
- 修改人
- 影响范围
- 问题描述
- 解决方案
- 验证结果
- 执行规则

---

Add whatever helps you do your job. This is your cheat sheet.

---

## 飞书自动化规范

### 创建文档时默认授权

- **规则：** 创建任何飞书文档后，自动将以下 App ID 添加为「可编辑」权限
- **App ID：** `cli_a9216994d8399bdb`（主账号，OpenClaw 飞书机器人）
- **生效时间：** 2026年3月7日
- **备注：** 因缺少 `drive:permission` 权限，目前需手动添加。授权后可通过 API 自动化。

### 飞书配置

- **App ID：** cli_a9216994d8399bdb
- **用户 Open ID：** ou_7d437ac748e446ef13a93da59643875f
- **群聊 ID（当前群）：** oc_624afd746429afe93c567d1a951b64d4
- **群聊 ID（Poetry・智囊团 AI全家桶）：** oc_8fb7b715b390717f27a474fe20a136e8
- **知识库空间 ID：** 7614511756731288773

### 任务通知发送规则

- **项目任务通知一律发送到 Poetry・智囊团群（oc_8fb7b715b390717f27a474fe20a136e8）**
- 每条通知单独圈对应成员，确保每人收到
- 生效时间：2026-03-10

## 配置变更自动保存规则（2026-03-29 新增）

**规则**：每次基础配置变更后，自动保存到 `docs/配置变更记录_YYYYMMDD.md`，无需用户提醒。
**目录**：`/Users/wilder.xuxiaohua/.openclaw/workspace/docs/`

---

## 📁 股票数据文件命名规范（2026-05-31 新增）

**目录：** `/Users/wilder.xuxiaohua/.openclaw/workspace/04_stock_data/`

**目录结构：**
```
04_stock_data/
├── 01_A股/
├── 02_港股/
└── 03_美股/
```

**文件命名格式：** `序号_股票名+代码_描述_日期.扩展名`

**示例：**
```
04_stock_data/
├── 01_A股/
│   └── 01_宁德时代300750_日K线数据_20260531.csv
├── 02_港股/
│   ├── 01_小米集团01810_日K线数据_20260531.csv
│   └── 02_小米集团01810_大跌原因分析_20260531.md
└── 03_美股/
    └── 01_苹果AAPL_日K线数据_20260531.csv
```

**分类选项：** 01_A股 / 02_港股 / 03_美股

**执行规则：**
- 目录按市场类型分组（01_A股、02_港股、03_美股）
- 文件序号在各自子目录内递增（01、02、03...）
- 股票名+代码连续写，无空格
- 日期格式：YYYYMMDD

---

## 📊 Finnhub API 配置（2026-05-31 新增）

### API 密钥
- **服务提供商**: Finnhub (finnhub.io)
- **API Key**: `d6ldd8…9lhg`
- **套餐**: 免费套餐
- **限制**: 每分钟 60 次调用

### 支持的市场
- **美股**: AAPL, GOOGL, MSFT 等
- **港股**: 0700.HK（腾讯）、9988.HK（阿里）等
- **A股**: 600519.SS（茅台）、000858.SZ（五粮液）等

### 配置位置
- **配置文件**: `~/.openclaw/workspace/skills/stock-watcher/scripts/config.py`
- **API 脚本**: `~/.openclaw/workspace/skills/stock-watcher/scripts/finnhub_api.py`

### 使用方法
```python
from scripts.finnhub_api import get_stock_quote, get_stock_profile, format_quote

# 查询美股
quote = get_stock_quote("AAPL")
profile = get_stock_profile("AAPL")
print(format_quote(quote, profile))

# 查询港股
quote = get_stock_quote("0700.HK")
```

### 股票代码格式
- 美股: 字母代码（如 `AAPL`）
- 港股: 数字.HK（如 `0700.HK`）
- A股沪市: 数字.SS（如 `600519.SS`）
- A股深市: 数字.SZ（如 `000858.SZ`）

### 与现有系统的配合
- **A 股为主**: 使用 stock-watcher（同花顺数据）
- **美股/港股为主**: 使用 Finnhub API
- **全球市场**: 两者结合使用

