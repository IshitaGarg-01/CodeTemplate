"""
Rate Limiter
============

Primary Requirements:
- Limit requests for each key, such as a user or IP address.
- Allow a fixed maximum number of requests in a time window.
- Reject requests after the limit is reached.
- Reset usage after the current window expires.

Entities:
- RateLimitRule
- RateLimitResult
- FixedWindowRateLimiter
"""

from datetime import datetime
from threading import RLock


class RateLimitRule:
    def __init__(self, max_requests: int, window_seconds: int):
        if max_requests <= 0:
            raise ValueError("max_requests must be positive")
        if window_seconds <= 0:
            raise ValueError("window_seconds must be positive")

        self.max_requests = max_requests
        self.window_seconds = window_seconds


class FixedWindowRateLimiter:
    def __init__(self, rule: RateLimitRule):
        self.rule = rule
        self.windows = {}
        self.lock = RLock()

    def allow_request(self, key: str) -> bool:
        now = datetime.now().timestamp()

        with self.lock:
            window = self.windows.get(key)

            if window is None:
                self.windows[key] = [now, 1]
                return True

            window_start, request_count = window

            if now - window_start >= self.rule.window_seconds:
                self.windows[key] = [now, 1]
                return True

            if request_count >= self.rule.max_requests:
                return False

            window[1] += 1
            return True


if __name__ == "__main__":
    limiter = FixedWindowRateLimiter(RateLimitRule(max_requests=3, window_seconds=60))

    for number in range(1, 5):
        allowed = limiter.allow_request("user-1")
        print(number, allowed)
