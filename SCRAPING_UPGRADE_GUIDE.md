# HƯỚNG DẪN NÂNG CẤP WEB SCRAPING

## Hiện tại hệ thống đang dùng 3 phương pháp:

### ✅ Phương pháp 1: API công khai (Đang dùng)
- Sử dụng ExchangeRate API (free)
- URL: https://api.exchangerate-api.com/v4/latest/USD
- Ưu điểm: Nhanh, ổn định, không bị chặn
- Nhược điểm: Giới hạn số request/ngày

### ✅ Phương pháp 2: Web Scraping cơ bản (Fallback)
- Dùng requests + BeautifulSoup
- Thử nhiều URL từ Investing.com
- Ưu điểm: Đơn giản, không cần cài thêm
- Nhược điểm: Dễ bị chặn, không parse được JavaScript

### ✅ Phương pháp 3: Dữ liệu mẫu (Backup)
- Tạo dữ liệu ngẫu nhiên để demo
- Luôn hoạt động
- Phù hợp cho testing

---

## 🚀 NÂNG CẤP: Sử dụng Selenium (Tùy chọn)

Nếu muốn scrape dữ liệu thực từ Investing.com khi JavaScript render:

### Bước 1: Cài đặt Selenium

```bash
pip install selenium webdriver-manager
```

### Bước 2: Tạo file `selenium_scraper.py`

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

def scrape_with_selenium():
    """Scrape Forex data với Selenium"""
    # Setup Chrome options
    chrome_options = Options()
    chrome_options.add_argument('--headless')  # Chạy ẩn
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    
    # Khởi tạo driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    try:
        # Truy cập trang
        driver.get('https://www.investing.com/currencies/streaming-forex-rates-majors')
        time.sleep(3)  # Đợi JavaScript load
        
        # Tìm bảng
        table = driver.find_element(By.ID, 'cr1')
        rows = table.find_elements(By.TAG_NAME, 'tr')
        
        forex_data = []
        for row in rows[1:]:  # Bỏ header
            cols = row.find_elements(By.TAG_NAME, 'td')
            if len(cols) >= 7:
                data = {
                    'symbol': cols[1].text,
                    'current_price': float(cols[2].text.replace(',', '')),
                    'high_price': float(cols[3].text.replace(',', '')),
                    'low_price': float(cols[4].text.replace(',', '')),
                    'change_value': float(cols[5].text.replace(',', '')),
                    'change_percent': float(cols[6].text.replace('%', ''))
                }
                forex_data.append(data)
        
        return forex_data
        
    finally:
        driver.quit()
```

### Bước 3: Tích hợp vào `forex_scraper.py`

Thêm vào đầu file:
```python
try:
    from services.scrapers.selenium_scraper import scrape_with_selenium
    SELENIUM_AVAILABLE = True
except:
    SELENIUM_AVAILABLE = False
```

Thêm vào phương pháp scraping:
```python
# Phương pháp 2.5: Selenium (nếu có)
if SELENIUM_AVAILABLE:
    print("🔍 Phương pháp 2.5: Thử Selenium...")
    data = scrape_with_selenium()
    if data:
        return data
```

---

## 🔍 TÌM API NỘI BỘ CỦA INVESTING.COM

### Cách tìm:

1. Mở https://www.investing.com/currencies/streaming-forex-rates-majors
2. Mở DevTools (F12) → Tab Network
3. Reload trang
4. Tìm request XHR/Fetch chứa dữ liệu JSON
5. Copy URL và headers

Ví dụ có thể tìm thấy:
```
https://api.investing.com/api/financialdata/...
Headers:
  - User-Agent: ...
  - Authorization: Bearer xxx
  - X-Requested-With: XMLHttpRequest
```

Sau đó dùng:
```python
headers = {
    'User-Agent': '...',
    'Authorization': 'Bearer xxx'
}
response = requests.get(api_url, headers=headers)
data = response.json()
```

---

## 📊 API FOREX MIỄN PHÍ KHÁC

1. **ExchangeRate-API** (Đang dùng)
   - URL: https://api.exchangerate-api.com/v4/latest/USD
   - Limit: 1,500 requests/month (free)

2. **Fixer.io**
   - URL: https://api.fixer.io/latest
   - Limit: 100 requests/month (free)

3. **CurrencyAPI**
   - URL: https://api.currencyapi.com/v3/latest
   - Limit: 300 requests/month (free)

4. **Open Exchange Rates**
   - URL: https://openexchangerates.org/api/latest.json
   - Limit: 1,000 requests/month (free)

---

## ✅ KẾT LUẬN

Hệ thống hiện tại **ĐÃ HOẠT ĐỘNG TỐT** với:
- API ExchangeRate (phương pháp chính)
- Fallback sang dữ liệu mẫu nếu API fails

**Chỉ cần nâng cấp Selenium nếu**:
- Muốn dữ liệu thực từ Investing.com
- Cần dữ liệu realtime chính xác 100%
- Có server/VPS để chạy Chrome headless

**Hiện tại không cần thiết** vì API đã đủ tốt cho mục đích học tập!
