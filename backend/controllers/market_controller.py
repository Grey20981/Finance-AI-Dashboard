"""
Market Controller - Xử lý logic nghiệp vụ thị trường
"""
from flask import jsonify
from models.market_data import MarketData
from models.analysis_report import AnalysisReport
from services.scrapers.forex_scraper import forex_scraper
from services.ai_brain.market_analyzer import analyzer
from datetime import datetime

class MarketController:
    def __init__(self):
        self.market_model = MarketData()
        self.report_model = AnalysisReport()
    
    def update_forex_data(self):
        """Cập nhật dữ liệu Forex"""
        try:
            # Scrape dữ liệu mới
            forex_data = forex_scraper.run_scraper()
            
            if not forex_data:
                return {
                    'success': False,
                    'message': 'Không thu thập được dữ liệu'
                }
            
            return {
                'success': True,
                'message': f'Đã cập nhật {len(forex_data)} cặp tiền',
                'data_count': len(forex_data),
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Lỗi cập nhật: {str(e)}'
            }
    
    def analyze_forex_market(self):
        """Phân tích thị trường Forex"""
        try:
            # Phân tích tất cả
            reports = analyzer.analyze_all_markets('forex')
            
            # Tạo báo cáo tổng hợp
            summary = analyzer.generate_daily_summary('forex')
            
            return {
                'success': True,
                'message': f'Đã phân tích {len(reports)} cặp tiền',
                'reports_count': len(reports),
                'summary': summary,
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Lỗi phân tích: {str(e)}'
            }
    
    def get_dashboard_data(self, market_type='forex'):
        """Lấy dữ liệu cho dashboard"""
        try:
            # Lấy dữ liệu thị trường mới nhất
            market_data = self.market_model.get_all_latest(market_type)
            
            # Lấy báo cáo phân tích hôm nay
            reports = self.report_model.get_today_reports(market_type)
            
            # Lấy cảnh báo biến động cao
            alerts = self.report_model.get_high_volatility_alerts()
            
            # Thống kê tổng quan
            stats = self._calculate_market_stats(market_data)
            
            return {
                'success': True,
                'data': {
                    'market_data': market_data,
                    'reports': reports,
                    'alerts': alerts,
                    'statistics': stats,
                    'last_update': datetime.now().isoformat()
                }
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Lỗi lấy dữ liệu: {str(e)}'
            }
    
    def get_symbol_detail(self, market_type, symbol):
        """Lấy chi tiết một symbol"""
        try:
            # Dữ liệu mới nhất
            latest = self.market_model.get_latest_by_symbol(market_type, symbol)
            
            # Lịch sử 7 ngày
            history = self.market_model.get_history(market_type, symbol, 7)
            
            # Báo cáo phân tích
            reports = self.report_model.get_by_symbol(market_type, symbol, 7)
            
            return {
                'success': True,
                'data': {
                    'latest': latest,
                    'history': history,
                    'reports': reports
                }
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Lỗi lấy chi tiết: {str(e)}'
            }
    
    def _calculate_market_stats(self, market_data):
        """Tính toán thống kê thị trường"""
        if not market_data:
            return {}
        
        total = len(market_data)
        positive = sum(1 for d in market_data if float(d.get('change_percent', 0)) > 0)
        negative = sum(1 for d in market_data if float(d.get('change_percent', 0)) < 0)
        neutral = total - positive - negative
        
        # Top gainers/losers
        sorted_data = sorted(
            market_data, 
            key=lambda x: float(x.get('change_percent', 0)), 
            reverse=True
        )
        
        top_gainers = sorted_data[:5]
        top_losers = sorted_data[-5:]
        
        return {
            'total_pairs': total,
            'positive_count': positive,
            'negative_count': negative,
            'neutral_count': neutral,
            'positive_percent': round((positive / total * 100), 2) if total > 0 else 0,
            'negative_percent': round((negative / total * 100), 2) if total > 0 else 0,
            'top_gainers': top_gainers,
            'top_losers': top_losers
        }

# Singleton instance
market_controller = MarketController()
