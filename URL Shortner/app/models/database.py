import sqlite3
from flask import g, current_app

def get_db():
    if 'db' not in g:
        # Extract file path from sqlite:/// URL format
        db_path = current_app.config['DATABASE_URI'].replace('sqlite:///', '')
        g.db = sqlite3.connect(
            db_path,
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()

def init_db():
    """Initializes the database schema if it doesn't exist."""
    # We create a dummy app context if running outside requests
    # But `init_db` is mostly called before app starts, so we can pass db_path directly
    import os
    db_path = "app.db" # Default fallback
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create the urls table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            short_code TEXT UNIQUE NOT NULL,
            long_url TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            expiry_at TIMESTAMP,
            click_count INTEGER DEFAULT 0
        )
    ''')
    
    # Create an index on short_code for fast lookups
    cursor.execute('''
        CREATE INDEX IF NOT EXISTS idx_short_code ON urls(short_code);
    ''')
    
    conn.commit()
    conn.close()
