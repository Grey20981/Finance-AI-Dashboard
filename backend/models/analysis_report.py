"""
Model: Analysis Report - Báo cáo phân tích AI
"""
from datetime import datetime
from config.database import db

class AnalysisReport:
    def __init__(self):
        self.table = "analysis_reports"
    
    def create_table(self):
        """Tạo bảng analysis_reports"""
        query = f"""
        CREATE TABLE IF NOT EXISTS {self.table} (
            id INT AUTO_INCREMENT PRIMARY KEY,
            report_date DATE NOT NULL,
            market_type VARCHAR(50) NOT NULL,
            symbol VARCHAR(50),
            volatility_level VARCHAR(20),
            volatility_score DECIMAL(10, 4),
            trend_direction VARCHAR(20),
            trend_confidence DECIMAL(5, 2),
            ai_summary TEXT,
            ai_recommendation TEXT,
            key_observations TEXT,
            risk_level VARCHAR(20),
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            INDEX idx_report_date (report_date),
            INDEX idx_market_symbol (market_type, symbol)
        )
        """
        db.execute_query(query)
    
    def insert(self, data):
        """Thêm báo cáo phân tích với connection riêng"""
        query = f"""
        INSERT INTO {self.table}
        (report_date, market_type, symbol, volatility_level, volatility_score,
         trend_direction, trend_confidence, ai_summary, ai_recommendation,
         key_observations, risk_level)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            data.get('report_date'),
            data.get('market_type'),
            data.get('symbol'),
            data.get('volatility_level'),
            data.get('volatility_score'),
            data.get('trend_direction'),
            data.get('trend_confidence'),
            data.get('ai_summary'),
            data.get('ai_recommendation'),
            data.get('key_observations'),
            data.get('risk_level')
        )
        
        # Sử dụng connection riêng
        conn = db.get_connection()
        if not conn:
            return False
        
        cursor = None
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
            return True
        except Exception as e:
            print(f"❌ Lỗi insert analysis_report: {e}")
            if conn:
                conn.rollback()
            return False
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
    
    def get_today_reports(self, market_type=None):
        """Lấy báo cáo hôm nay"""
        if market_type:
            query = f"""
            SELECT * FROM {self.table}
            WHERE report_date = CURDATE() AND market_type = %s
            ORDER BY created_at DESC
            """
            return db.fetch_all(query, (market_type,))
        else:
            query = f"""
            SELECT * FROM {self.table}
            WHERE report_date = CURDATE()
            ORDER BY created_at DESC
            """
            return db.fetch_all(query)
    
    def get_by_symbol(self, market_type, symbol, days=7):
        """Lấy báo cáo theo symbol"""
        query = f"""
        SELECT * FROM {self.table}
        WHERE market_type = %s AND symbol = %s
        AND report_date >= DATE_SUB(CURDATE(), INTERVAL %s DAY)
        ORDER BY report_date DESC
        """
        return db.fetch_all(query, (market_type, symbol, days))
    
    def get_high_volatility_alerts(self):
        """Lấy cảnh báo biến động cao"""
        query = f"""
        SELECT * FROM {self.table}
        WHERE report_date = CURDATE()
        AND volatility_level IN ('HIGH', 'EXTREME')
        ORDER BY volatility_score DESC
        """
        return db.fetch_all(query)
