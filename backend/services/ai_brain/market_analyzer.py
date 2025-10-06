"""
Market Analyzer - Phân tích thị trường thông minh
TỐI ƯU TỐC ĐỘ: Song song hóa + Giới hạn số lượng
"""
from datetime import datetime, timedelta
from concurrent.futures import ThreadPoolExecutor, as_completed
from models.market_data import MarketData
from models.analysis_report import AnalysisReport
from services.ai_brain.ollama_engine import ollama
from config.settings import (
    VOLATILITY_THRESHOLD_LOW,
    VOLATILITY_THRESHOLD_MEDIUM,
    VOLATILITY_THRESHOLD_HIGH,
    ENABLE_AI_ANALYSIS,
    AI_BATCH_SIZE,
    AI_PARALLEL_WORKERS
)

class MarketAnalyzer:
    def __init__(self):
        self.market_model = MarketData()
        self.report_model = AnalysisReport()
    
    def calculate_volatility(self, market_data):
        """Tính toán độ biến động"""
        try:
            high = float(market_data.get('high_price', 0))
            low = float(market_data.get('low_price', 0))
            current = float(market_data.get('current_price', 1))
            
            if current == 0:
                return 0
            
            # Tính volatility = (High - Low) / Current * 100
            volatility = ((high - low) / current) * 100
            return round(volatility, 4)
        except:
            return 0
    
    def classify_volatility(self, volatility_score):
        """Phân loại mức độ biến động"""
        if volatility_score < VOLATILITY_THRESHOLD_LOW:
            return "LOW"
        elif volatility_score < VOLATILITY_THRESHOLD_MEDIUM:
            return "MEDIUM"
        elif volatility_score < VOLATILITY_THRESHOLD_HIGH:
            return "HIGH"
        else:
            return "EXTREME"
    
    def detect_trend(self, market_data):
        """Phát hiện xu hướng"""
        try:
            change_percent = float(market_data.get('change_percent', 0))
            
            if change_percent > 0.3:
                return "BULLISH", min(abs(change_percent) * 20, 95)
            elif change_percent < -0.3:
                return "BEARISH", min(abs(change_percent) * 20, 95)
            else:
                return "SIDEWAYS", 60
        except:
            return "UNKNOWN", 0
    
    def assess_risk(self, volatility_level, trend_direction):
        """Đánh giá mức độ rủi ro"""
        risk_matrix = {
            ('LOW', 'SIDEWAYS'): 'LOW',
            ('LOW', 'BULLISH'): 'LOW',
            ('LOW', 'BEARISH'): 'LOW',
            ('MEDIUM', 'SIDEWAYS'): 'MEDIUM',
            ('MEDIUM', 'BULLISH'): 'MEDIUM',
            ('MEDIUM', 'BEARISH'): 'MEDIUM',
            ('HIGH', 'SIDEWAYS'): 'HIGH',
            ('HIGH', 'BULLISH'): 'HIGH',
            ('HIGH', 'BEARISH'): 'HIGH',
            ('EXTREME', 'SIDEWAYS'): 'EXTREME',
            ('EXTREME', 'BULLISH'): 'EXTREME',
            ('EXTREME', 'BEARISH'): 'EXTREME',
        }
        return risk_matrix.get((volatility_level, trend_direction), 'MEDIUM')
    
    def analyze_single_market(self, market_data, use_ai=True):
        """Phân tích một thị trường cụ thể - TỐI ƯU TỐC ĐỘ"""
        # Tính toán các chỉ số (nhanh)
        volatility_score = self.calculate_volatility(market_data)
        volatility_level = self.classify_volatility(volatility_score)
        trend_direction, trend_confidence = self.detect_trend(market_data)
        risk_level = self.assess_risk(volatility_level, trend_direction)
        
        # Gọi AI phân tích (chậm) - Có thể bỏ qua để tăng tốc
        ai_analysis = None
        if use_ai and ENABLE_AI_ANALYSIS:
            print(f"🤖 AI phân tích {market_data.get('symbol')}...")
            ai_analysis = ollama.analyze_market_data(market_data)
        
        # Tạo báo cáo
        report = {
            'report_date': datetime.now().date(),
            'market_type': market_data.get('market_type'),
            'symbol': market_data.get('symbol'),
            'volatility_level': volatility_level,
            'volatility_score': volatility_score,
            'trend_direction': trend_direction,
            'trend_confidence': trend_confidence,
            'ai_summary': ai_analysis or self._generate_quick_summary(market_data, volatility_level, trend_direction),
            'ai_recommendation': self._generate_recommendation(volatility_level, trend_direction),
            'key_observations': self._generate_observations(market_data, volatility_score),
            'risk_level': risk_level
        }
        
        return report
    
    def _generate_quick_summary(self, market_data, volatility_level, trend_direction):
        """Tạo summary nhanh không cần AI"""
        symbol = market_data.get('symbol')
        change = market_data.get('change_percent', 0)
        
        trend_text = {
            'BULLISH': 'đang tăng',
            'BEARISH': 'đang giảm',
            'SIDEWAYS': 'đi ngang'
        }.get(trend_direction, 'ổn định')
        
        vol_text = {
            'LOW': 'ít biến động',
            'MEDIUM': 'biến động trung bình',
            'HIGH': 'biến động cao',
            'EXTREME': 'biến động cực mạnh'
        }.get(volatility_level, '')
        
        return f"{symbol} {trend_text} {change:+.2f}%, {vol_text}. Thị trường đang trong xu hướng {trend_direction.lower()}."
    
    def _generate_recommendation(self, volatility_level, trend_direction):
        """Tạo khuyến nghị đơn giản"""
        recommendations = {
            ('LOW', 'BULLISH'): '✅ Thị trường ổn định, xu hướng tăng nhẹ. Phù hợp để quan sát và cân nhắc mua vào.',
            ('LOW', 'BEARISH'): '⚠️ Thị trường ổn định nhưng đang giảm nhẹ. Nên thận trọng.',
            ('LOW', 'SIDEWAYS'): '⏸️ Thị trường ít biến động, đi ngang. Có thể chờ tín hiệu rõ ràng hơn.',
            ('MEDIUM', 'BULLISH'): '📈 Biến động trung bình, xu hướng tăng. Cơ hội tốt nhưng cần quản lý rủi ro.',
            ('MEDIUM', 'BEARISH'): '📉 Biến động trung bình, xu hướng giảm. Nên cân nhắc cắt lỗ hoặc chờ đợi.',
            ('MEDIUM', 'SIDEWAYS'): '↔️ Biến động trung bình, chưa rõ hướng. Chờ tín hiệu đột phá.',
            ('HIGH', 'BULLISH'): '⚡ Biến động cao, tăng mạnh. Cơ hội lớn nhưng RỦI RO CAO! Chỉ dành cho người có kinh nghiệm.',
            ('HIGH', 'BEARISH'): '❌ Biến động cao, giảm mạnh. RỦI RO CỰC KỲ CAO! Nên tránh hoặc cắt lỗ.',
            ('HIGH', 'SIDEWAYS'): '🌪️ Biến động cao, không rõ hướng. RẤT RỦI RO! Không nên vào lệnh.',
            ('EXTREME', 'BULLISH'): '🚨 BIẾN ĐỘNG CỰC MẠNH! Tăng vọt nhưng CỰC KỲ NGUY HIỂM! Chỉ dành cho trader chuyên nghiệp.',
            ('EXTREME', 'BEARISH'): '🚨 BIẾN ĐỘNG CỰC MẠNH! Sụt giảm nghiêm trọng! TRÁNH XA!',
            ('EXTREME', 'SIDEWAYS'): '🚨 BIẾN ĐỘNG CỰC MẠNH! Thị trường hỗn loạn! KHÔNG NÊN GIAO DỊCH!',
        }
        return recommendations.get((volatility_level, trend_direction), 'Cần phân tích thêm.')
    
    def _generate_observations(self, market_data, volatility_score):
        """Tạo các quan sát chính"""
        observations = []
        
        change = float(market_data.get('change_percent', 0))
        if abs(change) > 1.0:
            observations.append(f"Biến động {abs(change):.2f}% - Mức cao trong ngày")
        
        if volatility_score > VOLATILITY_THRESHOLD_HIGH:
            observations.append(f"Cảnh báo: Độ biến động {volatility_score:.2f}% vượt ngưỡng an toàn")
        
        current = float(market_data.get('current_price', 0))
        high = float(market_data.get('high_price', 0))
        low = float(market_data.get('low_price', 0))
        
        if current == high:
            observations.append("Giá hiện tại = Giá cao nhất trong ngày")
        elif current == low:
            observations.append("Giá hiện tại = Giá thấp nhất trong ngày")
        
        return " | ".join(observations) if observations else "Không có quan sát đặc biệt"
    
    def analyze_all_markets(self, market_type='forex'):
        """Phân tích tất cả thị trường - SONG SONG HÓA ĐỂ NHANH HƠN"""
        print(f"\n🔍 Bắt đầu phân tích thị trường {market_type.upper()}...")
        
        all_data = self.market_model.get_all_latest(market_type)
        
        # Giới hạn số lượng để tăng tốc
        limited_data = all_data[:AI_BATCH_SIZE]
        print(f"📊 Phân tích {len(limited_data)}/{len(all_data)} cặp tiền (giới hạn để tăng tốc)")
        
        reports = []
        
        # Phân tích song song với ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=AI_PARALLEL_WORKERS) as executor:
            # Submit các task
            future_to_data = {
                executor.submit(self._analyze_and_save, data, i < 3): data  # Chỉ 3 cặp đầu dùng AI
                for i, data in enumerate(limited_data)
            }
            
            # Thu thập kết quả
            for future in as_completed(future_to_data):
                try:
                    report = future.result()
                    if report:
                        reports.append(report)
                except Exception as e:
                    print(f"❌ Lỗi phân tích: {e}")
        
        print(f"✅ Hoàn thành phân tích {len(reports)} cặp tiền")
        return reports
    
    def _analyze_and_save(self, data, use_ai=False):
        """Helper: Phân tích và lưu vào DB"""
        try:
            report = self.analyze_single_market(data, use_ai=use_ai)
            self.report_model.insert(report)
            print(f"✅ Đã phân tích {data.get('symbol')}")
            return report
        except Exception as e:
            print(f"❌ Lỗi phân tích {data.get('symbol')}: {e}")
            return None
    
    def generate_daily_summary(self, market_type='forex'):
        """Tạo báo cáo tổng hợp hàng ngày"""
        print(f"\n📊 Tạo báo cáo tổng hợp {market_type.upper()}...")
        
        all_data = self.market_model.get_all_latest(market_type)
        if not all_data:
            return "Chưa có dữ liệu để phân tích."
        
        summary = ollama.generate_daily_summary(all_data)
        return summary

# Singleton instance
analyzer = MarketAnalyzer()
