# 使用指南

## 查詢照片

系統生成的 Markdown 檔案支持各種查詢：

```bash
# 查找所有有人物的照片
grep -r "【人物】有人" output/

# 查找特定季節
grep -r "【場景】.*夏" output/

# 統計風景照
grep -r "【照片】.*風景" output/ | wc -l
```

## 監控進度

```bash
# 查看當前進度
cat progress.json

# 監控日誌
tail -f daily_log.txt

# 查看系統狀態
launchctl list | grep photo-analysis
```

## 管理自動執行

```bash
# 暫停
launchctl unload ~/Library/LaunchAgents/com.user.photo-analysis.plist

# 恢復
launchctl load ~/Library/LaunchAgents/com.user.photo-analysis.plist
```
