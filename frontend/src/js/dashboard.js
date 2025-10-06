// Dashboard.js - JavaScript chính cho dashboard

const API_BASE = 'http://localhost:5000/api';

// Hiển thị/ẩn loading
function showLoading(show = true) {
    const overlay = document.getElementById('loadingOverlay');
    overlay.style.display = show ? 'flex' : 'none';
}

// Hiển thị thông báo
function showNotification(message, type = 'info') {
    alert(message); // Có thể thay bằng toast notification đẹp hơn
}

// Format số tiền
function formatPrice(price) {
    if (!price) return '--';
    return parseFloat(price).toFixed(4);
}

// Format phần trăm
function formatPercent(percent) {
    if (!percent) return '--';
    const num = parseFloat(percent);
    const sign = num >= 0 ? '+' : '';
    return `${sign}${num.toFixed(2)}%`;
}

// Format datetime
function formatDateTime(dateStr) {
    if (!dateStr) return '--';
    const date = new Date(dateStr);
    return date.toLocaleString('vi-VN');
}

// Chạy cập nhật đầy đủ
async function runFullUpdate() {
    showLoading(true);
    try {
        const response = await fetch(`${API_BASE}/run-full-update`, {
            method: 'POST'
        });
        const result = await response.json();
        
        if (result.success) {
            showNotification('✅ Cập nhật và phân tích thành công!');
            // Reload dữ liệu
            await loadDashboardData();
        } else {
            showNotification('❌ Lỗi: ' + (result.message || 'Unknown error'), 'error');
        }
    } catch (error) {
        showNotification('❌ Lỗi kết nối: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

// Load dữ liệu dashboard
async function loadDashboardData() {
    try {
        const response = await fetch(`${API_BASE}/dashboard/forex`);
        const result = await response.json();
        
        if (result.success) {
            const data = result.data;
            
            // Cập nhật thống kê
            updateStats(data.statistics);
            
            // Cập nhật cảnh báo
            updateAlerts(data.alerts);
            
            // Cập nhật top movers
            updateTopMovers(data.statistics);
            
            // Cập nhật bảng dữ liệu
            updateMarketTable(data.market_data);
            
            // Cập nhật báo cáo AI
            updateAIReports(data.reports);
            
            // Cập nhật thời gian
            document.getElementById('lastUpdate').textContent = formatDateTime(data.last_update);
        }
    } catch (error) {
        console.error('Lỗi load dashboard:', error);
    }
}

// Cập nhật thống kê
function updateStats(stats) {
    if (!stats) return;
    
    document.getElementById('totalPairs').textContent = stats.total_pairs || 0;
    document.getElementById('positivePairs').textContent = 
        `${stats.positive_count || 0} (${stats.positive_percent || 0}%)`;
    document.getElementById('negativePairs').textContent = 
        `${stats.negative_count || 0} (${stats.negative_percent || 0}%)`;
}

// Cập nhật cảnh báo
function updateAlerts(alerts) {
    const container = document.getElementById('alertsContainer');
    
    if (!alerts || alerts.length === 0) {
        container.innerHTML = '<p class="no-data">Không có cảnh báo biến động cao</p>';
        document.getElementById('highVolatility').textContent = '0';
        return;
    }
    
    document.getElementById('highVolatility').textContent = alerts.length;
    
    container.innerHTML = alerts.map(alert => `
        <div class="alert-card">
            <div class="alert-info">
                <h3>${alert.symbol}</h3>
                <p>${alert.ai_summary || 'Biến động cao được phát hiện'}</p>
            </div>
            <div class="alert-badge">
                ${alert.volatility_level}
            </div>
        </div>
    `).join('');
}

// Cập nhật top movers
function updateTopMovers(stats) {
    if (!stats) return;
    
    // Top Gainers
    const gainersContainer = document.getElementById('topGainers');
    if (stats.top_gainers && stats.top_gainers.length > 0) {
        gainersContainer.innerHTML = stats.top_gainers.map(item => `
            <div class="mover-item">
                <span class="mover-name">${item.symbol}</span>
                <span class="mover-change positive">
                    ${formatPercent(item.change_percent)}
                </span>
            </div>
        `).join('');
    } else {
        gainersContainer.innerHTML = '<p class="no-data">Chưa có dữ liệu</p>';
    }
    
    // Top Losers
    const losersContainer = document.getElementById('topLosers');
    if (stats.top_losers && stats.top_losers.length > 0) {
        losersContainer.innerHTML = stats.top_losers.map(item => `
            <div class="mover-item">
                <span class="mover-name">${item.symbol}</span>
                <span class="mover-change negative">
                    ${formatPercent(item.change_percent)}
                </span>
            </div>
        `).join('');
    } else {
        losersContainer.innerHTML = '<p class="no-data">Chưa có dữ liệu</p>';
    }
}

// Cập nhật bảng dữ liệu
function updateMarketTable(marketData) {
    const tbody = document.getElementById('marketTableBody');
    
    if (!marketData || marketData.length === 0) {
        tbody.innerHTML = '<tr><td colspan="8" class="no-data">Chưa có dữ liệu</td></tr>';
        return;
    }
    
    tbody.innerHTML = marketData.map(item => {
        const changeClass = parseFloat(item.change_percent) >= 0 ? 'price-positive' : 'price-negative';
        const changeSign = parseFloat(item.change_percent) >= 0 ? '▲' : '▼';
        
        // Tính volatility
        const volatility = calculateVolatility(item);
        const volClass = getVolatilityClass(volatility);
        
        // Xác định xu hướng
        const trend = getTrendIcon(item.change_percent);
        
        return `
            <tr>
                <td><strong>${item.symbol}</strong></td>
                <td>${formatPrice(item.current_price)}</td>
                <td class="${changeClass}">${changeSign} ${formatPrice(Math.abs(item.change_value))}</td>
                <td class="${changeClass}">${formatPercent(item.change_percent)}</td>
                <td>${formatPrice(item.high_price)}</td>
                <td>${formatPrice(item.low_price)}</td>
                <td>
                    <span class="volatility-badge ${volClass}">
                        ${volatility.toFixed(2)}%
                    </span>
                </td>
                <td>${trend}</td>
            </tr>
        `;
    }).join('');
}

// Tính volatility
function calculateVolatility(item) {
    const high = parseFloat(item.high_price) || 0;
    const low = parseFloat(item.low_price) || 0;
    const current = parseFloat(item.current_price) || 1;
    
    if (current === 0) return 0;
    return ((high - low) / current) * 100;
}

// Lấy class volatility
function getVolatilityClass(volatility) {
    if (volatility < 0.5) return 'volatility-low';
    if (volatility < 1.5) return 'volatility-medium';
    return 'volatility-high';
}

// Lấy icon xu hướng
function getTrendIcon(changePercent) {
    const change = parseFloat(changePercent) || 0;
    if (change > 0.5) return '📈 Tăng';
    if (change < -0.5) return '📉 Giảm';
    return '↔️ Ngang';
}

// Cập nhật báo cáo AI
function updateAIReports(reports) {
    const container = document.getElementById('aiReportsContainer');
    
    if (!reports || reports.length === 0) {
        container.innerHTML = '<p class="no-data">Chưa có báo cáo AI. Chạy phân tích để xem.</p>';
        return;
    }
    
    container.innerHTML = reports.slice(0, 10).map(report => `
        <div class="ai-report-card">
            <div class="report-header">
                <div class="report-title">
                    ${report.symbol} - ${report.trend_direction}
                </div>
                <div class="volatility-badge ${getVolatilityClass(report.volatility_score)}">
                    ${report.volatility_level}
                </div>
            </div>
            <div class="report-content">
                <p><strong>📊 Phân tích AI:</strong></p>
                <p>${report.ai_summary || 'Đang xử lý...'}</p>
                <p style="margin-top: 10px;"><strong>💡 Khuyến nghị:</strong></p>
                <p>${report.ai_recommendation || 'Chưa có khuyến nghị'}</p>
            </div>
            <div class="report-meta">
                <div class="meta-item">
                    <span>🎯 Độ tin cậy:</span>
                    <strong>${report.trend_confidence}%</strong>
                </div>
                <div class="meta-item">
                    <span>⚠️ Rủi ro:</span>
                    <strong>${report.risk_level}</strong>
                </div>
            </div>
        </div>
    `).join('');
}

// Auto load khi trang load
document.addEventListener('DOMContentLoaded', function() {
    console.log('📊 Dashboard loaded');
    
    // Load dữ liệu ban đầu
    loadDashboardData();
    
    // Auto refresh mỗi 5 phút
    setInterval(loadDashboardData, 5 * 60 * 1000);
});
