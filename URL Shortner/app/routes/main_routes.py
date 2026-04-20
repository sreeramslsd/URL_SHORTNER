from flask import Blueprint, render_template, redirect, url_for, abort
from datetime import datetime
from app.services.url_service import URLService
from app.services.analytics_service import AnalyticsService

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/dashboard')
def dashboard():
    urls = AnalyticsService.get_all_urls()
    return render_template('dashboard.html', urls=urls)

@main_bp.route('/analytics')
def analytics():
    # Load basic stats 
    stats = AnalyticsService.get_global_stats()
    return render_template('analytics.html', stats=stats)

@main_bp.route('/<short_code>')
def redirect_to_url(short_code):
    url_data = URLService.get_url_details(short_code)
    
    if not url_data:
        return render_template('error.html', message="The link you clicked is invalid or does not exist."), 404
    
    # Check expiry
    expiry = url_data['expiry_at']
    if expiry:
        # SQLite returns strings for datetime if we don't parse it. 
        # Detect_types handles most, but we fallback just in case
        if isinstance(expiry, str):
            expiry = datetime.strptime(expiry, '%Y-%m-%d %H:%M:%S')
        
        if datetime.now() > expiry:
            return render_template('error.html', message="This link has expired."), 410 # Gone

    # Increment analytics async or sync (sync here for simplicity)
    URLService.increment_click(short_code)
    
    return redirect(url_data['long_url'], code=301)
