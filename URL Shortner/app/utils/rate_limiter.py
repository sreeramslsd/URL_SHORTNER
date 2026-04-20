import time

# A simple dictionary-based in-memory rate limiter.
# Format: { 'ip_address': [timestamp1, timestamp2, ...] }
request_history = {}

# Constants
MAX_REQUESTS = 60 # 60 requests
TIME_WINDOW = 60  # per 60 seconds

def is_rate_limited(ip_address):
    """
    Checks if an IP address has exceeded the rate limit.
    Returns True if limited, False otherwise.
    """
    current_time = time.time()
    
    if ip_address not in request_history:
        request_history[ip_address] = []
        
    # Filter out timestamps older than the time window
    request_history[ip_address] = [
        t for t in request_history[ip_address] 
        if current_time - t <= TIME_WINDOW
    ]
    
    if len(request_history[ip_address]) >= MAX_REQUESTS:
        return True # Rate limited
        
    # Add current timestamp
    request_history[ip_address].append(current_time)
    return False
