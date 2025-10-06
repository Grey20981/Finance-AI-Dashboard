"""
Volatility Calculator - Tính toán độ biến động
"""
import math
from statistics import mean, stdev

class VolatilityCalculator:
    
    @staticmethod
    def calculate_intraday_volatility(high, low, current):
        """Tính volatility trong ngày"""
        try:
            if current == 0:
                return 0
            return ((high - low) / current) * 100
        except:
            return 0
    
    @staticmethod
    def calculate_historical_volatility(price_history, period=20):
        """Tính volatility lịch sử (Historical Volatility)"""
        try:
            if len(price_history) < 2:
                return 0
            
            # Tính log returns
            returns = []
            for i in range(1, len(price_history)):
                if price_history[i-1] > 0:
                    ret = math.log(price_history[i] / price_history[i-1])
                    returns.append(ret)
            
            if len(returns) < 2:
                return 0
            
            # Tính độ lệch chuẩn
            volatility = stdev(returns) * math.sqrt(252) * 100  # Annualized
            return round(volatility, 4)
            
        except Exception as e:
            print(f"❌ Lỗi tính historical volatility: {e}")
            return 0
    
    @staticmethod
    def calculate_atr(high_prices, low_prices, close_prices, period=14):
        """Tính Average True Range (ATR)"""
        try:
            if len(high_prices) < period or len(low_prices) < period or len(close_prices) < period:
                return 0
            
            true_ranges = []
            for i in range(1, len(high_prices)):
                tr = max(
                    high_prices[i] - low_prices[i],
                    abs(high_prices[i] - close_prices[i-1]),
                    abs(low_prices[i] - close_prices[i-1])
                )
                true_ranges.append(tr)
            
            if len(true_ranges) < period:
                return 0
            
            atr = mean(true_ranges[-period:])
            return round(atr, 6)
            
        except Exception as e:
            print(f"❌ Lỗi tính ATR: {e}")
            return 0
    
    @staticmethod
    def calculate_price_range_percent(high, low, current):
        """Tính % khoảng giá (High-Low) so với giá hiện tại"""
        try:
            if current == 0:
                return 0
            return ((high - low) / current) * 100
        except:
            return 0
    
    @staticmethod
    def get_volatility_level(volatility_score):
        """Phân loại mức độ biến động"""
        if volatility_score < 0.5:
            return "Rất thấp", "🟢"
        elif volatility_score < 1.0:
            return "Thấp", "🟡"
        elif volatility_score < 2.0:
            return "Trung bình", "🟠"
        elif volatility_score < 3.0:
            return "Cao", "🔴"
        else:
            return "Cực cao", "🚨"

# Singleton instance
volatility_calc = VolatilityCalculator()
