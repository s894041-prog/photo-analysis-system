# 照片智能分析系統 📸

用 Google Gemini 3.1 Flash-Lite Vision API 自動分析個人照片庫，生成結構化的知識庫。

## ⚡ 快速開始

```bash
# 1. 複製倉庫
git clone https://github.com/s894041-prog/photo-analysis-system.git
cd photo-analysis-system

# 2. 安裝依賴
pip install -r requirements.txt

# 3. 配置 config.py
nano config.py  # 填入 API Key 和照片路徑

# 4. 測試
python3 photo_analysis_daily.py

# 5. 自動執行（可選）
bash install_launchd.sh
```

## 🎯 功能

- ✅ **自動分析** - Vision API 智能識別人物、場景、活動、物體
- ✅ **進度追蹤** - 支持斷點續傳
- ✅ **自動排程** - Launchd 每日自動執行
- ✅ **完全免費** - Gemini Free Tier
- ✅ **隱私優先** - 所有數據留在本地

## 📊 支持的分析維度

```
【人物】有無、人數、性別、年齡、表情、姿勢、互動
【場景】室內/戶外、地點、天氣、光線、季節
【活動】主要活動類型
【物體】動物、交通工具、食物、植物
【照片】類型、色調、品質
```

## 📁 目錄結構

```
photo-analysis-system/
├── README.md
├── config.py
├── requirements.txt
├── photo_analysis_daily.py
├── set_wake_time.py
├── install_launchd.sh
├── com.user.photo-analysis.plist
├── docs/
│   ├── INSTALLATION.md
│   └── USAGE.md
└── examples/
    └── sample_output/2026-05.md
```

## 💰 成本

- **免費方案**：完全免費，35-55 天完成
- **加速方案**：~$36 USD，24 小時完成

## 📖 詳細文檔

- [安裝指南](./docs/INSTALLATION.md)
- [使用說明](./docs/USAGE.md)

## 🙏 致謝

感謝 [陳乃誠老師](https://example.com) 的數據發想啟發。

---

**狀態**：✅ 穩定運行 | **最後更新**：2026-05-12
