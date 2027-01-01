"""
Rate Limiter
============

Primary Requirements:
Support rate limiting on a per-user basis.
Support two rate limiting algorithms: a fixed window counter and a token bucket, selectable at runtime.
For the fixed window, enforce a fixed number of allowed requests (e.g., 100) within a defined time window (e.g., 60 seconds).
For the token bucket, allow short bursts up to a fixed capacity with tokens refilled at a constant rate.
Reject requests that exceed the allowed limit and return an appropriate response.
Provide a simple way to simulate requests in a demo or main method.

Entities:
- RateLimitRule
- RateLimitResult
- FixedWindowRateLimiter
"""

from datetime import datetime
from threading import RLock
from abc import ABC, abstractmethod


class RateLimitResult:
    def __init__(self, allowed: bool, remaining: int, retry_after_seconds: float = 0.0):
        self.allowed = allowed
        self.remaining = remaining
        self.retry_after_seconds = retry_after_seconds


class RateLimitRule:
    def __init__(
        self,
        max_requests: int = 100,
        window_seconds: int = 60,
        capacity: int = None,
        refill_rate: float = None,
    ):
        if max_requests <= 0:
            raise ValueError("max_requests must be positive")
        if window_seconds <= 0:
            raise ValueError("window_seconds must be positive")

        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.capacity = capacity
        self.refill_rate = refill_rate


class RateLimitStrategy(ABC):
    @abstractmethod
    def allow_request(self, key: str) -> RateLimitResult:
        pass


class FixedWindowRateLimiter(RateLimitStrategy):
    def __init__(self, rule: RateLimitRule):
        self.rule = rule
        self.windows = {}
        self.lock = RLock()

    def allow_request(self, key: str) -> RateLimitResult:
        now = datetime.now().timestamp()

        with self.lock:
            window = self.windows.get(key)

            if window is None:
                self.windows[key] = [now, 1]
                return RateLimitResult(True, self.rule.max_requests - 1, 0)

            window_start, request_count = window

            if now - window_start >= self.rule.window_seconds:
                self.windows[key] = [now, 1]
                return RateLimitResult(True, self.rule.max_requests - 1, 0)

            if request_count >= self.rule.max_requests:
                retry_after = max(0.0, self.rule.window_seconds - (now - window_start))
                return RateLimitResult(False, 0, retry_after)

            window[1] += 1
            return RateLimitResult(True, self.rule.max_requests - window[1], 0)


class TokenBucket:
    def __init__(self, capacity: int, refill_rate: float):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = float(capacity)
        self.last_refill = datetime.now().timestamp()

    def allow_request(self) -> tuple:
        now = datetime.now().timestamp()
        elapsed = now - self.last_refill

        self.tokens = min(
            float(self.capacity),
            self.tokens + elapsed * self.refill_rate,
        )
        self.last_refill = now

        if self.tokens < 1:
            retry_after = (1 - self.tokens) / self.refill_rate
            return False, 0, retry_after

        self.tokens -= 1
        return True, int(self.tokens), 0.0


class TokenBucketRateLimiter(RateLimitStrategy):
    def __init__(self, capacity: int, refill_rate: float):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        if refill_rate <= 0:
            raise ValueError("refill_rate must be positive")

        self.capacity = capacity
        self.refill_rate = refill_rate
        self.buckets = {}
        self.lock = RLock()

    def allow_request(self, key: str) -> RateLimitResult:
        with self.lock:
            bucket = self.buckets.get(key)
            if bucket is None:
                bucket = TokenBucket(self.capacity, self.refill_rate)
                self.buckets[key] = bucket

            allowed, remaining, retry_after = bucket.allow_request()
            return RateLimitResult(allowed, remaining, retry_after)


class PerUserRateLimiter:
    def __init__(self, strategy: RateLimitStrategy):
        self.strategy = strategy

    def allow_request(self, user_id: str) -> RateLimitResult:
        if not user_id:
            raise ValueError("user_id is required")
        return self.strategy.allow_request(user_id)


if __name__ == "__main__":
    fixed_strategy = FixedWindowRateLimiter(
        RateLimitRule(max_requests=3, window_seconds=60)
    )
    fixed_limiter = PerUserRateLimiter(fixed_strategy)

    print("Fixed window:")
    for number in range(1, 5):
        result = fixed_limiter.allow_request("user-1")
        print(number, result.allowed, result.remaining)

    bucket_strategy = TokenBucketRateLimiter(capacity=3, refill_rate=1)
    bucket_limiter = PerUserRateLimiter(bucket_strategy)

    print("Token bucket:")
    for number in range(1, 6):
        result = bucket_limiter.allow_request("user-2")
        print(number, result.allowed, result.remaining)
