# 安裝指南

## 快速開始

### 1. 取得 API Key
- 訪問 https://aistudio.google.com/
- 點擊「Get API key」→ 「Create API key」
- 複製 API Key

### 2. 複製倉庫
```bash
git clone https://github.com/s894041-prog/photo-analysis-system.git
cd photo-analysis-system
```

### 3. 安裝依賴
```bash
pip install -r requirements.txt
```

### 4. 編輯 config.py
```bash
nano config.py
```

修改：
- `API_KEY` = 你的 API Key
- `PHOTO_DIR` = 照片資料夾路徑（例：/Volumes/志益資料/照片）

### 5. 測試
```bash
python3 photo_analysis_daily.py
```

### 6. 設置自動執行（可選）
```bash
bash install_launchd.sh
```

## 詳細安裝說明

詳見本目錄中的完整文檔。
