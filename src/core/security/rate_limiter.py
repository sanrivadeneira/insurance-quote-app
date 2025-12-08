import time

class RateLimiter:
    def __init__(self, max_requests: int, window_seconds: int):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = {}

    def is_allowed(self, ip: str) -> bool:
        current_time = time.time()

        if ip not in self.requests:
            self.requests[ip] = []

        # Remove old timestamps
        self.requests[ip] = [
            t for t in self.requests[ip]
            if t > current_time - self.window_seconds
        ]

        # Check rate limit
        if len(self.requests[ip]) >= self.max_requests:
            return False

        # Record request
        self.requests[ip].append(current_time)
        return True


# ✅ Instancia lista para importar
rate_limiter = RateLimiter(
    max_requests=10,
    window_seconds=60
)
