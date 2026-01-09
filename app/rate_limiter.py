import redis

class RateLimiter:
    def __init__(self, host="redis", port=6379, db=0):
        self.redis = redis.Redis(
            host=host,
            port=port,
            db=db,
            decode_responses=True
        )

    def _get_key(self, ip_address, api_route):
        return f"rate_limit:{ip_address}:{api_route}"

    def allow_request(self, ip_address, api_route, max_requests, window_seconds):
        key = self._get_key(ip_address, api_route)

        current_count = self.redis.incr(key)

        if current_count == 1:
            self.redis.expire(key, window_seconds)

        return current_count <= max_requests
