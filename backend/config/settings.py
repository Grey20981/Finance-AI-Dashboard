"""
Settings Configuration - Cấu hình hệ thống
"""
import os
import logging
from pathlib import Path

# API và Ollama Config - TỐI ƯU TỐC ĐỘ
OLLAMA_PATH = os.environ.get("OLLAMA_PATH", r"C:\Users\qvinh\AppData\Local\Programs\Ollama\ollama.exe")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2:1b")  # Model nhỏ nhất = nhanh nhất
OLLAMA_FORCE_CLI = os.environ.get("OLLAMA_FORCE_CLI", "0") == "1"  # Dùng API (nhanh hơn CLI)
OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434")

# Ollama Temperatures - Giảm độ sáng tạo để nhanh hơn
TEMPERATURES = {
    "creative": float(os.environ.get("OLLAMA_TEMP_CREATIVE", "0.5")),
    "precise": float(os.environ.get("OLLAMA_TEMP_PRECISE", "0.1")),
}
OLLAMA_REQUEST_TIMEOUT = int(os.environ.get("OLLAMA_REQUEST_TIMEOUT", "30"))  # Giảm từ 120s xuống 30s
OLLAMA_RETRY = int(os.environ.get("OLLAMA_RETRY", "1"))  # Chỉ thử 1 lần

OLLAMA_REQUEST_TIMEOUT = int(os.environ.get("OLLAMA_REQUEST_TIMEOUT", "30"))  # Giảm từ 120s xuống 30s
OLLAMA_RETRY = int(os.environ.get("OLLAMA_RETRY", "1"))  # Chỉ thử 1 lần

# Cache & Performance
ENABLE_AI_ANALYSIS = os.environ.get("ENABLE_AI_ANALYSIS", "1") == "1"  # Bật/tắt AI
AI_BATCH_SIZE = int(os.environ.get("AI_BATCH_SIZE", "5"))  # Phân tích tối đa 5 cặp tiền/lần
AI_PARALLEL_WORKERS = int(os.environ.get("AI_PARALLEL_WORKERS", "3"))  # 3 workers song song

# Logging Config
LOG_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "logs"))
Path(LOG_DIR).mkdir(parents=True, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, "finance_ai.log")

logging.basicConfig(
    level=logging.INFO,
    filename=LOG_FILE,
    format="%(asctime)s %(levelname)s %(message)s"
)

# Server Config
HOST = "0.0.0.0"
PORT = 5000
DEBUG = True

# Scraping Config
INVESTING_BASE_URL = "https://vn.investing.com"
SCRAPING_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7',
}

# Market URLs
MARKET_URLS = {
    'forex': 'https://vn.investing.com/currencies/',
    'futures': 'https://vn.investing.com/commodities/',
    'stocks': 'https://vn.investing.com/equities/',
    'crypto': 'https://vn.investing.com/crypto/currencies'
}

# Top cặp tiền Forex cần theo dõi
FOREX_PAIRS = [
    'EUR/USD', 'GBP/USD', 'USD/JPY', 'USD/CHF', 
    'AUD/USD', 'USD/CAD', 'NZD/USD', 'EUR/GBP'
]

# Thời gian cập nhật (phút)
UPDATE_INTERVAL = 15

# Ngưỡng cảnh báo biến động (%)
VOLATILITY_THRESHOLD_LOW = 0.5
VOLATILITY_THRESHOLD_MEDIUM = 1.0
VOLATILITY_THRESHOLD_HIGH = 2.0
