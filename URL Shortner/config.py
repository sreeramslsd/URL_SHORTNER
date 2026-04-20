import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "fallback-secret-key-for-dev")
    DATABASE_URI = os.environ.get("DATABASE_URI", "sqlite:///app.db")
    # Base URL used for links (will be dynamically overridden by request.host_url in API)
    BASE_URL = os.environ.get("BASE_URL", "http://localhost:5000/")
