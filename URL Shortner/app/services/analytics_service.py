from app.models.database import get_db

class AnalyticsService:
    @staticmethod
    def get_global_stats():
        db = get_db()
        cursor = db.cursor()
        
        stats = {}
        
        cursor.execute("SELECT COUNT(*) as total_links FROM urls")
        stats['total_links'] = cursor.fetchone()['total_links']
        
        cursor.execute("SELECT SUM(click_count) as total_clicks FROM urls")
        result = cursor.fetchone()
        stats['total_clicks'] = result['total_clicks'] if result['total_clicks'] else 0
        
        return stats

    @staticmethod
    def get_recent_urls(limit=10):
        db = get_db()
        cursor = db.cursor()
        
        cursor.execute(
            "SELECT short_code, long_url, click_count, created_at, expiry_at "
            "FROM urls ORDER BY created_at DESC LIMIT ?", 
            (limit,)
        )
        
        urls = []
        for row in cursor.fetchall():
            row_dict = dict(row)
            if row_dict.get('created_at'):
                row_dict['created_at'] = row_dict['created_at'].strftime('%Y-%m-%d %H:%M:%S') if hasattr(row_dict['created_at'], 'strftime') else str(row_dict['created_at'])
            if row_dict.get('expiry_at'):
                row_dict['expiry_at'] = row_dict['expiry_at'].strftime('%Y-%m-%d %H:%M:%S') if hasattr(row_dict['expiry_at'], 'strftime') else str(row_dict['expiry_at'])
            urls.append(row_dict)
            
        return urls

    @staticmethod
    def get_all_urls():
        db = get_db()
        cursor = db.cursor()
        
        cursor.execute(
            "SELECT short_code, long_url, click_count, created_at, expiry_at "
            "FROM urls ORDER BY created_at DESC"
        )
        
        urls = []
        for row in cursor.fetchall():
            # Convert row to dict to easily serialize to JSON later
            row_dict = dict(row)
            if row_dict.get('created_at'):
                row_dict['created_at'] = row_dict['created_at'].strftime('%Y-%m-%d %H:%M:%S') if hasattr(row_dict['created_at'], 'strftime') else str(row_dict['created_at'])
            if row_dict.get('expiry_at'):
                row_dict['expiry_at'] = row_dict['expiry_at'].strftime('%Y-%m-%d %H:%M:%S') if hasattr(row_dict['expiry_at'], 'strftime') else str(row_dict['expiry_at'])
            urls.append(row_dict)
            
        return urls
