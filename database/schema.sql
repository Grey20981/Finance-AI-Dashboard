-- Finance AI Database Schema
-- Database cho hệ thống phân tích tài chính AI

-- Tạo database
CREATE DATABASE IF NOT EXISTS train CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE train;

-- Bảng market_data: Lưu dữ liệu thị trường
CREATE TABLE IF NOT EXISTS market_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    market_type VARCHAR(50) NOT NULL COMMENT 'Loại thị trường: forex, stocks, crypto, futures',
    symbol VARCHAR(50) NOT NULL COMMENT 'Mã cặp tiền hoặc mã chứng khoán',
    name VARCHAR(255) COMMENT 'Tên đầy đủ',
    current_price DECIMAL(18, 6) COMMENT 'Giá hiện tại',
    open_price DECIMAL(18, 6) COMMENT 'Giá mở cửa',
    high_price DECIMAL(18, 6) COMMENT 'Giá cao nhất trong ngày',
    low_price DECIMAL(18, 6) COMMENT 'Giá thấp nhất trong ngày',
    close_price DECIMAL(18, 6) COMMENT 'Giá đóng cửa',
    change_percent DECIMAL(10, 4) COMMENT 'Phần trăm thay đổi',
    change_value DECIMAL(18, 6) COMMENT 'Giá trị thay đổi',
    volume BIGINT COMMENT 'Khối lượng giao dịch',
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT 'Thời gian ghi nhận',
    
    INDEX idx_market_symbol (market_type, symbol),
    INDEX idx_timestamp (timestamp),
    INDEX idx_symbol (symbol)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Dữ liệu thị trường thô';

-- Bảng analysis_reports: Lưu báo cáo phân tích AI
CREATE TABLE IF NOT EXISTS analysis_reports (
    id INT AUTO_INCREMENT PRIMARY KEY,
    report_date DATE NOT NULL COMMENT 'Ngày báo cáo',
    market_type VARCHAR(50) NOT NULL COMMENT 'Loại thị trường',
    symbol VARCHAR(50) COMMENT 'Mã cặp tiền/chứng khoán',
    
    -- Phân tích biến động
    volatility_level VARCHAR(20) COMMENT 'Mức độ biến động: LOW, MEDIUM, HIGH, EXTREME',
    volatility_score DECIMAL(10, 4) COMMENT 'Điểm số biến động',
    
    -- Phân tích xu hướng
    trend_direction VARCHAR(20) COMMENT 'Hướng xu hướng: BULLISH, BEARISH, SIDEWAYS',
    trend_confidence DECIMAL(5, 2) COMMENT 'Độ tin cậy xu hướng (0-100%)',
    
    -- Phân tích AI
    ai_summary TEXT COMMENT 'Tóm tắt phân tích từ AI',
    ai_recommendation TEXT COMMENT 'Khuyến nghị từ AI',
    key_observations TEXT COMMENT 'Các quan sát chính',
    
    -- Đánh giá rủi ro
    risk_level VARCHAR(20) COMMENT 'Mức độ rủi ro: LOW, MEDIUM, HIGH, EXTREME',
    
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT 'Thời gian tạo báo cáo',
    
    INDEX idx_report_date (report_date),
    INDEX idx_market_symbol (market_type, symbol),
    INDEX idx_volatility (volatility_level),
    INDEX idx_risk (risk_level)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Báo cáo phân tích AI';

-- View: Báo cáo hôm nay
CREATE OR REPLACE VIEW today_reports AS
SELECT 
    ar.*,
    md.current_price,
    md.change_percent,
    md.timestamp as last_price_update
FROM analysis_reports ar
LEFT JOIN (
    SELECT 
        market_type, 
        symbol, 
        current_price, 
        change_percent, 
        timestamp,
        ROW_NUMBER() OVER (PARTITION BY market_type, symbol ORDER BY timestamp DESC) as rn
    FROM market_data
) md ON ar.market_type = md.market_type 
    AND ar.symbol = md.symbol 
    AND md.rn = 1
WHERE ar.report_date = CURDATE()
ORDER BY ar.created_at DESC;

-- View: Top biến động
CREATE OR REPLACE VIEW top_volatility AS
SELECT 
    ar.*,
    md.current_price,
    md.change_percent
FROM analysis_reports ar
LEFT JOIN (
    SELECT 
        market_type, 
        symbol, 
        current_price, 
        change_percent,
        ROW_NUMBER() OVER (PARTITION BY market_type, symbol ORDER BY timestamp DESC) as rn
    FROM market_data
) md ON ar.market_type = md.market_type 
    AND ar.symbol = md.symbol 
    AND md.rn = 1
WHERE ar.report_date = CURDATE()
    AND ar.volatility_level IN ('HIGH', 'EXTREME')
ORDER BY ar.volatility_score DESC;

-- Insert sample data (nếu cần test)
-- INSERT INTO market_data (market_type, symbol, name, current_price, high_price, low_price, change_percent)
-- VALUES ('forex', 'EUR/USD', 'Euro vs US Dollar', 1.0850, 1.0870, 1.0830, 0.15);

COMMIT;

-- Hiển thị các bảng đã tạo
SHOW TABLES;
