"""
照片分析系統配置檔
修改以下內容後執行腳本
"""

import os

# ========== 必須修改 ==========
API_KEY = "your-api-key-here"  # 替換為你的 Gemini API Key
PHOTO_DIR = "/path/to/your/photos"  # 照片資料夾路徑

# ========== 自動設置 ==========
ANALYSIS_DIR = os.path.join(PHOTO_DIR, "analysis")
PROGRESS_FILE = os.path.join(ANALYSIS_DIR, "progress.json")
LOG_FILE = os.path.join(ANALYSIS_DIR, "daily_log.txt")

# ========== API 配置 ==========
MODEL = "gemini-3.1-flash-lite"
DAILY_LIMIT = 800
RATE_LIMIT_DELAY = 2

# ========== 排程配置 ==========
EXECUTION_HOUR = 20
EXECUTION_MINUTE = 0
WAKE_HOUR = 19
WAKE_MINUTE = 55

# ========== Vision 提示詞 ==========
VISION_PROMPT = """分析這張照片，用繁體中文回答以下項目（簡潔格式）：

【人物】有人/無人 | 人數 | 性別(男/女/不確定) | 年齡段(嬰兒/小孩/青少年/成人/老人) | 表情(開心/難過/驚訝/生氣/無表情/不確定) | 姿勢(站立/坐著/躺著/跳躍/跑步/其他) | 互動(無/握手/擁抱/親吻/對話/其他)

【場景】室內/戶外 | 具體地點(家裡/海灘/山/森林/公園/辦公室/其他) | 天氣(晴天/陰天/雨天/雪天) | 光線(白天/黃昏/夜晚/日出/日落/其他) | 季節(春/夏/秋/冬)

【活動】主要活動(吃飯/睡覺/玩耍/工作/運動/拍照/其他)

【物體】動物(有/無，名稱) | 交通工具(有/無，名稱) | 食物(有/無，名稱) | 植物(有/無，名稱)

【照片】類型(自拍/風景/人物照/合照/微距/其他) | 色調(溫暖/冷色/黑白/其他) | 品質(清晰/模糊/曝光不足/曝光過度)

格式：用 | 分隔，簡潔回答，不要重複「不確定」的項目。"""
