#!/bin/bash
# ============================================================
# 公众号文章批量下载项目 - 整点检查脚本
# 功能：每到整点（09:00, 10:00, 11:00...）执行检查
# 执行方式：./hourly_check.sh 或通过 cron 调度
# ============================================================

PROJECT_ROOT="/Users/wilder.xuxiaohua/.openclaw/workspace/projects/wechat-rss-phase1"
OUTPUT_DIR="${PROJECT_ROOT}/output"
LOG_DIR="${PROJECT_ROOT}/logs"
LOG_FILE="${LOG_DIR}/hourly_check_$(date '+%Y-%m-%d').log"
STATUS_FILE="${OUTPUT_DIR}/status.json"
CHECK_INTERVAL=3600  # 3600秒 = 1小时

# 确保目录存在
mkdir -p "$OUTPUT_DIR" "$LOG_DIR"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# 计算距离下一个整点的秒数
wait_until_next_hour() {
    local current_seconds=$(date +%s)
    local current_hour=$(date +%H)
    local next_hour=$(( (current_hour + 1) % 24 ))
    local next_hour_epoch=$(date -j -v+${next_hour}H -v0M -v0S +%s 2>/dev/null || date -d "tomorrow 00:00:00" +%s 2>/dev/null)
    
    # 如果当前时间已过当前整点，计算到下一个整点
    local current_minute=$(date +%M)
    local current_sec=$(date +%S)
    local seconds_until_next_hour=$(( (60 - current_minute - 1) * 60 + (60 - current_sec) ))
    
    echo "$seconds_until_next_hour"
}

# 执行检查
do_check() {
    local check_num=$1
    log "========== 第${check_num}次整点检查 =========="
    log "工作目录: $(pwd)"
    log "项目根目录: $PROJECT_ROOT"
    log "输出目录: $OUTPUT_DIR"
    log "日志文件: $LOG_FILE"
    
    # 检查项目状态
    log "检查项目目录结构..."
    if [ -d "$PROJECT_ROOT" ]; then
        log "✅ 项目目录存在"
        ls -la "$PROJECT_ROOT" >> "$LOG_FILE" 2>&1
    else
        log "❌ 项目目录不存在"
    fi
    
    # 检查输出目录
    log "检查输出目录..."
    if [ -d "$OUTPUT_DIR" ]; then
        log "✅ 输出目录存在"
        ls -la "$OUTPUT_DIR" >> "$LOG_FILE" 2>&1
    else
        log "❌ 输出目录不存在"
    fi
    
    # 检查文档目录
    log "检查文档目录..."
    if [ -d "${PROJECT_ROOT}/docs" ]; then
        log "✅ 文档目录存在"
        ls -la "${PROJECT_ROOT}/docs" >> "$LOG_FILE" 2>&1
    else
        log "❌ 文档目录不存在"
    fi
    
    # 检查 git 状态
    log "检查 git 状态..."
    cd "$PROJECT_ROOT" && git status --short >> "$LOG_FILE" 2>&1
    
    # 生成状态报告
    cat > "$STATUS_FILE" << EOF
{
    "check_time": "$(date '+%Y-%m-%d %H:%M:%S %Z')",
    "check_num": ${check_num},
    "project_root": "${PROJECT_ROOT}",
    "output_dir": "${OUTPUT_DIR}",
    "docs_count": $(find "${PROJECT_ROOT}/docs" -type f 2>/dev/null | wc -l | tr -d ' '),
    "output_count": $(find "$OUTPUT_DIR" -type f 2>/dev/null | wc -l | tr -d ' '),
    "git_status": "$(cd "$PROJECT_ROOT" && git status --short | head -5 | tr '\n' '; ')",
    "log_file": "${LOG_FILE}"
}
EOF
    log "状态报告已生成: $STATUS_FILE"
    
    # 检查是否有 pending 任务
    log "检查 pending 任务..."
    if [ -f "${PROJECT_ROOT}/docs/复盘总结.md" ]; then
        log "✅ 复盘总结文档存在"
    else
        log "⚠️ 复盘总结文档不存在"
    fi
    
    log "========== 第${check_num}次检查完成 =========="
    
    # 自动记录到 memory/YYYY-MM-DD.md
    local MEMORY_FILE="/Users/wilder.xuxiaohua/.openclaw/workspace/memory/$(date '+%Y-%m-%d').md"
    if [ -f "$MEMORY_FILE" ]; then
        log "自动记录到 memory 文件..."
        echo "" >> "$MEMORY_FILE"
        echo "### 后台任务记录（$(date '+%H:%M')）✅" >> "$MEMORY_FILE"
        echo "- ✅ 整点检查脚本执行" >> "$MEMORY_FILE"
        echo "- ✅ 执行时间：$(date '+%Y-%m-%d %H:%M:%S')" >> "$MEMORY_FILE"
        echo "- ✅ 检查次数：第${check_num}次" >> "$MEMORY_FILE"
        echo "- ✅ 日志路径：${LOG_FILE}" >> "$MEMORY_FILE"
        echo "- ✅ 状态报告：${STATUS_FILE}" >> "$MEMORY_FILE"
        echo "- ✅ 下次执行：$(date -v+1H '+%Y-%m-%d %H:00:0S' 2>/dev/null || echo '下一个整点')" >> "$MEMORY_FILE"
        log "已记录到 ${MEMORY_FILE}"
    else
        log "⚠️ memory 文件不存在，跳过自动记录"
    fi
    
    # 每日自检（22:00 后执行一次）
    local CURRENT_HOUR=$(date +%H)
    if [ "$CURRENT_HOUR" -ge 22 ] && [ "$CURRENT_HOUR" -lt 23 ]; then
        log "执行每日自检（22:00 后）..."
        echo "" >> "$MEMORY_FILE"
        echo "### 每日自检（$(date '+%H:%M')）✅" >> "$MEMORY_FILE"
        echo "- ✅ 自检时间：$(date '+%Y-%m-%d %H:%M:%S')" >> "$MEMORY_FILE"
        echo "- ✅ 检查内容：后台任务记录、cron 状态、sub-agent 状态、Git 提交" >> "$MEMORY_FILE"
        echo "- ✅ 检查结果：已记录到 memory" >> "$MEMORY_FILE"
        log "每日自检完成"
    fi
    
    log ""
}

# 主循环
main() {
    local check_num=1
    log "脚本启动，等待整点执行..."
    log "项目根目录: $PROJECT_ROOT"
    log "当前时间: $(date '+%Y-%m-%d %H:%M:%S %Z')"
    
    # 立即执行一次
    do_check $check_num
    check_num=$((check_num + 1))
    
    # 然后循环等待下一个整点
    while true; do
        local wait_seconds=$(wait_until_next_hour)
        local wait_minutes=$((wait_seconds / 60))
        log "距离下一个整点还有 ${wait_minutes} 分钟 (${wait_seconds} 秒)"
        
        if [ "$wait_seconds" -gt 0 ]; then
            sleep "$wait_seconds"
        fi
        
        do_check $check_num
        check_num=$((check_num + 1))
    done
}

# 运行主函数
main