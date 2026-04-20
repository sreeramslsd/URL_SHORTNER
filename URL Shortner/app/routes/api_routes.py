from flask import Blueprint, request, jsonify, current_app
from datetime import datetime
from app.utils.rate_limiter import is_rate_limited
from app.utils.validators import is_valid_url
from app.services.url_service import URLService
from app.services.analytics_service import AnalyticsService

api_bp = Blueprint('api', __name__)

@api_bp.before_request
def check_rate_limit():
    ip = request.remote_addr
    if is_rate_limited(ip):
        return jsonify({"error": "Too many requests. Please try again later."}), 429

@api_bp.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    
    if not data or 'url' not in data:
        return jsonify({"error": "Missing 'url' parameter"}), 400
        
    long_url = data['url']
    
    if not is_valid_url(long_url):
        return jsonify({"error": "Invalid URL format"}), 400
        
    # Optional Expiry mapping
    expiry_at = None
    if 'expiry' in data:
        from datetime import timedelta
        now = datetime.now()
        val = data['expiry']
        if val == '1h':
            expiry_at = now + timedelta(hours=1)
        elif val == '1d':
            expiry_at = now + timedelta(days=1)
        elif val == '1w':
            expiry_at = now + timedelta(weeks=1)
        elif val == '1m':
            expiry_at = now + timedelta(days=30)
            
    # Generate
    short_code = URLService.create_short_url(long_url, expiry_at)
    
    # Construct complete URL dynamically based on how the server is accessed
    short_url = f"{request.host_url}{short_code}"
    
    return jsonify({
        "short_url": short_url,
        "short_code": short_code,
        "long_url": long_url,
        "expiry_at": expiry_at.strftime('%Y-%m-%d %H:%M:%S') if expiry_at else None
    }), 201

@api_bp.route('/stats', methods=['GET'])
def get_stats():
    # Return JSON stats for dynamic loading (like charts)
    stats = AnalyticsService.get_global_stats()
    return jsonify(stats)
