"""
Main Server - Flask Web Application
"""
import sys
import os

# Thêm đường dẫn để import được các module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from config.database import db
from config.settings import HOST, PORT, DEBUG
from models.market_data import MarketData
from models.analysis_report import AnalysisReport
from controllers.market_controller import market_controller

# Khởi tạo Flask app
app = Flask(__name__, 
            template_folder='../frontend/views',
            static_folder='../frontend/src')
CORS(app)

# Khởi tạo database
def init_database():
    """Khởi tạo database và các bảng"""
    print("\n🔧 Khởi tạo database...")
    conn = db.connect()
    if conn:
        market_model = MarketData()
        report_model = AnalysisReport()
        
        market_model.create_table()
        report_model.create_table()
        
        print("✅ Database đã sẵn sàng!")

# Routes - Trang web
@app.route('/')
def index():
    """Trang chủ - Dashboard"""
    return render_template('dashboard.html')

@app.route('/forex')
def forex_page():
    """Trang chi tiết Forex"""
    return render_template('forex_detail.html')

@app.route('/reports')
def reports_page():
    """Trang báo cáo"""
    return render_template('reports.html')

# API Routes
@app.route('/api/update-forex', methods=['POST'])
def api_update_forex():
    """API: Cập nhật dữ liệu Forex"""
    result = market_controller.update_forex_data()
    return jsonify(result)

@app.route('/api/analyze-forex', methods=['POST'])
def api_analyze_forex():
    """API: Phân tích thị trường Forex"""
    result = market_controller.analyze_forex_market()
    return jsonify(result)

@app.route('/api/dashboard/<market_type>')
def api_dashboard(market_type):
    """API: Lấy dữ liệu dashboard"""
    result = market_controller.get_dashboard_data(market_type)
    return jsonify(result)

@app.route('/api/symbol/<market_type>/<symbol>')
def api_symbol_detail(market_type, symbol):
    """API: Lấy chi tiết symbol"""
    result = market_controller.get_symbol_detail(market_type, symbol)
    return jsonify(result)

@app.route('/api/run-full-update', methods=['POST'])
def api_run_full_update():
    """API: Chạy cập nhật và phân tích đầy đủ"""
    print("\n🚀 Bắt đầu cập nhật và phân tích toàn bộ...")
    
    # Bước 1: Cập nhật dữ liệu
    update_result = market_controller.update_forex_data()
    if not update_result['success']:
        return jsonify(update_result)
    
    # Bước 2: Phân tích
    analyze_result = market_controller.analyze_forex_market()
    
    return jsonify({
        'success': True,
        'update': update_result,
        'analysis': analyze_result
    })

@app.route('/api/health')
def api_health():
    """API: Kiểm tra health"""
    return jsonify({
        'status': 'running',
        'service': 'Finance AI Dashboard',
        'database': 'connected' if db.connection else 'disconnected'
    })

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# Main
if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 FINANCE AI DASHBOARD - STARTING...")
    print("="*60)
    print(f"📊 Database: train")
    print(f"🔌 MySQL: 127.0.0.1:3306")
    
    # Khởi tạo database
    init_database()
    
    print(f"\n🌐 Server đang chạy tại: http://{HOST}:{PORT}")
    print("📊 Dashboard: http://localhost:5000")
    print("💱 Forex Detail: http://localhost:5000/forex")
    print("📈 Reports: http://localhost:5000/reports")
    print("\n💡 Sử dụng API:")
    print("   POST /api/update-forex - Cập nhật dữ liệu")
    print("   POST /api/analyze-forex - Phân tích AI")
    print("   POST /api/run-full-update - Cập nhật + Phân tích")
    print("   GET  /api/dashboard/forex - Lấy dữ liệu dashboard")
    print("\n" + "="*60)
    
    # Chạy server
    app.run(host=HOST, port=PORT, debug=DEBUG)
