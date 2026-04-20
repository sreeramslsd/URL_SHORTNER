from datetime import datetime
from app.models.database import get_db
from app.services.encoding_service import EncodingService

class URLService:
    @staticmethod
    def create_short_url(long_url, expiry_at=None):
        db = get_db()
        cursor = db.cursor()
        
        # Check if the URL already exists (to avoid duplicate entries for the same long URL)
        cursor.execute("SELECT short_code FROM urls WHERE long_url = ?", (long_url,))
        result = cursor.fetchone()
        if result:
            return result['short_code']
        
        # Insert a placeholder row to get a unique ID
        cursor.execute(
            "INSERT INTO urls (long_url, short_code, expiry_at) VALUES (?, 'PENDING', ?)",
            (long_url, expiry_at)
        )
        db.commit()
        
        url_id = cursor.lastrowid
        
        # Generate short code from ID
        # Add a large offset so IDs don't start at 'a', 'b', 'c' (Makes them look more random/professional)
        short_code = EncodingService.encode(url_id + 100000)
        
        # Update the row with the actual short code
        cursor.execute(
            "UPDATE urls SET short_code = ? WHERE id = ?",
            (short_code, url_id)
        )
        db.commit()
        
        return short_code

    @staticmethod
    def get_url_details(short_code):
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM urls WHERE short_code = ?", (short_code,))
        return cursor.fetchone()

    @staticmethod
    def increment_click(short_code):
        db = get_db()
        db.execute(
            "UPDATE urls SET click_count = click_count + 1 WHERE short_code = ?",
            (short_code,)
        )
        db.commit()
