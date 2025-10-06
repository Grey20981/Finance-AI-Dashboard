"""
Trend Detector - Phát hiện xu hướng thị trường
"""
from statistics import mean

class TrendDetector:
    
    @staticmethod
    def detect_simple_trend(change_percent):
        """Phát hiện xu hướng đơn giản dựa trên % thay đổi"""
        if change_percent > 0.3:
            return "Tăng", "📈", "bullish"
        elif change_percent < -0.3:
            return "Giảm", "📉", "bearish"
        else:
            return "Đi ngang", "↔️", "sideways"
    
    @staticmethod
    def detect_trend_strength(change_percent):
        """Đánh giá sức mạnh xu hướng"""
        abs_change = abs(change_percent)
        
        if abs_change < 0.3:
            return "Rất yếu", 20
        elif abs_change < 0.7:
            return "Yếu", 40
        elif abs_change < 1.5:
            return "Trung bình", 60
        elif abs_change < 3.0:
            return "Mạnh", 80
        else:
            return "Rất mạnh", 95
    
    @staticmethod
    def detect_price_position(current, high, low):
        """Xác định vị trí giá hiện tại trong range"""
        try:
            if high == low:
                return "Giữa", 50
            
            position_pct = ((current - low) / (high - low)) * 100
            
            if position_pct > 80:
                return "Gần đỉnh", position_pct
            elif position_pct > 60:
                return "Trên trung bình", position_pct
            elif position_pct > 40:
                return "Trung bình", position_pct
            elif position_pct > 20:
                return "Dưới trung bình", position_pct
            else:
                return "Gần đáy", position_pct
        except:
            return "Không xác định", 50
    
    @staticmethod
    def detect_moving_average_trend(price_history, period=20):
        """Phát hiện xu hướng dựa trên moving average"""
        try:
            if len(price_history) < period:
                return "Không đủ dữ liệu", "⏸️", 0
            
            ma = mean(price_history[-period:])
            current_price = price_history[-1]
            
            diff_percent = ((current_price - ma) / ma) * 100
            
            if diff_percent > 1:
                return "Tăng mạnh trên MA", "📈", diff_percent
            elif diff_percent > 0:
                return "Tăng nhẹ trên MA", "📊", diff_percent
            elif diff_percent > -1:
                return "Giảm nhẹ dưới MA", "📊", diff_percent
            else:
                return "Giảm mạnh dưới MA", "📉", diff_percent
                
        except Exception as e:
            print(f"❌ Lỗi tính MA trend: {e}")
            return "Không xác định", "⏸️", 0
    
    @staticmethod
    def detect_reversal_signal(current, high, low, change_percent):
        """Phát hiện tín hiệu đảo chiều"""
        signals = []
        
        # Kiểm tra Doji (giá đóng cửa gần giá mở cửa)
        if abs(change_percent) < 0.1:
            signals.append("Doji - Có thể đảo chiều")
        
        # Kiểm tra giá gần đỉnh/đáy
        try:
            range_size = high - low
            if range_size > 0:
                position = (current - low) / range_size
                
                if position > 0.9 and change_percent < 0:
                    signals.append("Từ chối đỉnh - Có thể đảo chiều giảm")
                elif position < 0.1 and change_percent > 0:
                    signals.append("Từ chối đáy - Có thể đảo chiều tăng")
        except:
            pass
        
        return signals if signals else ["Không có tín hiệu đảo chiều rõ ràng"]
    
    @staticmethod
    def get_trend_emoji(trend_direction):
        """Lấy emoji tương ứng với xu hướng"""
        emoji_map = {
            'bullish': '📈',
            'bearish': '📉',
            'sideways': '↔️',
            'BULLISH': '📈',
            'BEARISH': '📉',
            'SIDEWAYS': '↔️',
        }
        return emoji_map.get(trend_direction, '📊')
    
    @staticmethod
    def analyze_comprehensive_trend(market_data, price_history=None):
        """Phân tích xu hướng toàn diện"""
        result = {
            'simple_trend': None,
            'trend_strength': None,
            'price_position': None,
            'ma_trend': None,
            'reversal_signals': [],
            'summary': ""
        }
        
        # Xu hướng đơn giản
        change_pct = market_data.get('change_percent', 0)
        trend_name, trend_emoji, trend_type = TrendDetector.detect_simple_trend(change_pct)
        result['simple_trend'] = {
            'name': trend_name,
            'emoji': trend_emoji,
            'type': trend_type
        }
        
        # Sức mạnh xu hướng
        strength_name, strength_score = TrendDetector.detect_trend_strength(change_pct)
        result['trend_strength'] = {
            'name': strength_name,
            'score': strength_score
        }
        
        # Vị trí giá
        current = market_data.get('current_price', 0)
        high = market_data.get('high_price', 0)
        low = market_data.get('low_price', 0)
        
        position_name, position_pct = TrendDetector.detect_price_position(current, high, low)
        result['price_position'] = {
            'name': position_name,
            'percentage': position_pct
        }
        
        # MA trend (nếu có lịch sử)
        if price_history and len(price_history) >= 20:
            ma_trend_name, ma_emoji, ma_diff = TrendDetector.detect_moving_average_trend(price_history)
            result['ma_trend'] = {
                'name': ma_trend_name,
                'emoji': ma_emoji,
                'diff_percent': ma_diff
            }
        
        # Tín hiệu đảo chiều
        result['reversal_signals'] = TrendDetector.detect_reversal_signal(
            current, high, low, change_pct
        )
        
        # Tóm tắt
        result['summary'] = f"{trend_emoji} {trend_name} ({strength_name}) - Giá {position_name}"
        
        return result

# Singleton instance
trend_detector = TrendDetector()
