"""
Ollama Engine - Bộ não AI sử dụng Ollama
"""
import subprocess
import json
import requests
import logging
from config.settings import (
    OLLAMA_PATH, 
    OLLAMA_MODEL, 
    OLLAMA_FORCE_CLI, 
    OLLAMA_HOST,
    TEMPERATURES,
    OLLAMA_REQUEST_TIMEOUT,
    OLLAMA_RETRY
)

class OllamaEngine:
    def __init__(self):
        self.model = OLLAMA_MODEL
        self.host = OLLAMA_HOST
        self.use_cli = OLLAMA_FORCE_CLI
        self.timeout = OLLAMA_REQUEST_TIMEOUT
        self.retry = OLLAMA_RETRY
        self.logger = logging.getLogger(__name__)
    
    def generate_via_api(self, prompt, system_prompt=None, temperature="precise"):
        """Gọi Ollama qua API với retry"""
        temp_value = TEMPERATURES.get(temperature, 0.25)
        
        for attempt in range(self.retry):
            try:
                url = f"{self.host}/api/generate"
                payload = {
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": temp_value
                    }
                }
                if system_prompt:
                    payload["system"] = system_prompt
                
                response = requests.post(url, json=payload, timeout=self.timeout)
                if response.status_code == 200:
                    result = response.json().get("response", "")
                    self.logger.info(f"✅ Ollama API thành công (attempt {attempt + 1})")
                    return result
                else:
                    self.logger.warning(f"⚠️ Ollama API lỗi {response.status_code} (attempt {attempt + 1})")
            except Exception as e:
                self.logger.error(f"❌ Ollama API exception: {e} (attempt {attempt + 1})")
                if attempt < self.retry - 1:
                    continue
        
        return None
    
    def generate_via_cli(self, prompt):
        """Gọi Ollama qua CLI (dự phòng)"""
        for attempt in range(self.retry):
            try:
                cmd = [OLLAMA_PATH, "run", self.model, prompt]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=self.timeout)
                if result.returncode == 0:
                    self.logger.info(f"✅ Ollama CLI thành công (attempt {attempt + 1})")
                    return result.stdout.strip()
                else:
                    self.logger.warning(f"⚠️ Ollama CLI lỗi (attempt {attempt + 1}): {result.stderr}")
            except Exception as e:
                self.logger.error(f"❌ Ollama CLI exception: {e} (attempt {attempt + 1})")
                if attempt < self.retry - 1:
                    continue
        
        return None
    
    def generate(self, prompt, system_prompt=None, temperature="precise"):
        """Generate text từ Ollama"""
        if self.use_cli:
            return self.generate_via_cli(prompt)
        else:
            return self.generate_via_api(prompt, system_prompt, temperature)
    
    def analyze_market_data(self, market_data):
        """Phân tích dữ liệu thị trường - TỐI ƯU TỐC ĐỘ"""
        system_prompt = """Bạn là chuyên gia phân tích tài chính. Trả lời NGẮN GỌN bằng tiếng Việt, TỐI ĐA 2 CÂU."""
        
        prompt = f"""Phân tích {market_data.get('symbol')}: giá {market_data.get('current_price')}, thay đổi {market_data.get('change_percent')}%. 
Xu hướng và mức độ biến động? (2 câu ngắn)"""
        
        return self.generate(prompt, system_prompt, temperature="precise")
    
    def generate_daily_summary(self, all_market_data):
        """Tạo báo cáo tổng hợp hàng ngày - TỐI ƯU TỐC ĐỘ"""
        system_prompt = """Chuyên gia tài chính. Trả lời NGẮN GỌN, TỐI ĐA 3 CÂU."""
        
        # Chỉ lấy top 5 để nhanh
        top_data = sorted(all_market_data, key=lambda x: abs(float(x.get('change_percent', 0))), reverse=True)[:5]
        summary_text = "Top 5 biến động:\n" + "\n".join([f"- {item['symbol']}: {item['change_percent']}%" for item in top_data])
        
        prompt = f"""{summary_text}
Nhận xét thị trường? (3 câu ngắn)"""
        
        return self.generate(prompt, system_prompt, temperature="creative")
    
    def explain_volatility(self, volatility_score, symbol):
        """Giải thích biến động bằng ngôn ngữ đơn giản"""
        system_prompt = """Bạn là giáo viên tài chính, giải thích khái niệm cho người mới học.
Trả lời ngắn gọn, đơn giản như đang nói chuyện trực tiếp."""
        
        prompt = f"""
Cặp tiền {symbol} có độ biến động {volatility_score}%.

Giải thích đơn giản (tối đa 3 câu):
1. Điều này có nghĩa là gì?
2. Rủi ro ra sao?
3. Nên làm gì?
"""
        return self.generate(prompt, system_prompt, temperature="creative")

# Singleton instance
ollama = OllamaEngine()
