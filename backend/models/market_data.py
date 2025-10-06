"""
Model: Market Data - Dữ liệu thị trường
"""
from datetime import datetime
from config.database import db

class MarketData:
    def __init__(self):
        self.table = "market_data"
    
    def create_table(self):
        """Tạo bảng market_data"""
        query = f"""
        CREATE TABLE IF NOT EXISTS {self.table} (
            id INT AUTO_INCREMENT PRIMARY KEY,
            market_type VARCHAR(50) NOT NULL,
            symbol VARCHAR(50) NOT NULL,
            name VARCHAR(255),
            current_price DECIMAL(18, 6),
            open_price DECIMAL(18, 6),
            high_price DECIMAL(18, 6),
            low_price DECIMAL(18, 6),
            close_price DECIMAL(18, 6),
            change_percent DECIMAL(10, 4),
            change_value DECIMAL(18, 6),
            volume BIGINT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            INDEX idx_market_symbol (market_type, symbol),
            INDEX idx_timestamp (timestamp)
        )
        """
        db.execute_query(query)
    
    def insert(self, data):
        """Thêm dữ liệu thị trường với connection riêng"""
        query = f"""
        INSERT INTO {self.table} 
        (market_type, symbol, name, current_price, open_price, high_price, 
         low_price, close_price, change_percent, change_value, volume)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            data.get('market_type'),
            data.get('symbol'),
            data.get('name'),
            data.get('current_price'),
            data.get('open_price'),
            data.get('high_price'),
            data.get('low_price'),
            data.get('close_price'),
            data.get('change_percent'),
            data.get('change_value'),
            data.get('volume')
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
            print(f"❌ Lỗi insert market_data: {e}")
            if conn:
                conn.rollback()
            return False
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
    
    def get_latest_by_symbol(self, market_type, symbol):
        """Lấy dữ liệu mới nhất theo symbol"""
        query = f"""
        SELECT * FROM {self.table}
        WHERE market_type = %s AND symbol = %s
        ORDER BY timestamp DESC LIMIT 1
        """
        return db.fetch_one(query, (market_type, symbol))
    
    def get_history(self, market_type, symbol, days=7):
        """Lấy lịch sử dữ liệu"""
        query = f"""
        SELECT * FROM {self.table}
        WHERE market_type = %s AND symbol = %s
        AND timestamp >= DATE_SUB(NOW(), INTERVAL %s DAY)
        ORDER BY timestamp DESC
        """
        return db.fetch_all(query, (market_type, symbol, days))
    
    def get_all_latest(self, market_type):
        """Lấy tất cả dữ liệu mới nhất theo loại thị trường"""
        query = f"""
        SELECT t1.* FROM {self.table} t1
        INNER JOIN (
            SELECT symbol, MAX(timestamp) as max_time
            FROM {self.table}
            WHERE market_type = %s
            GROUP BY symbol
        ) t2 ON t1.symbol = t2.symbol AND t1.timestamp = t2.max_time
        WHERE t1.market_type = %s
        ORDER BY ABS(t1.change_percent) DESC
        """
        return db.fetch_all(query, (market_type, market_type))
