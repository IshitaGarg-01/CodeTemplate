"""

NotificationSystem is a system that sends notifications to users.

Primary Requirements:
- User should be able to send notifications based on the setting (different types of strategies)
- Asynchronous notification delivery.
- Retry on failure.
- Single notification at a time. (bulk in follow up)
- Notification delivery callbacks.

Scope:
- Concurrent operations handling.
- Consistency of data.
- Scalability.

Class Design:

Notification:
- subject (str) [Optional]
- body (str)

NotificationStrategy(ABC):
- send(user_id: str, notification: Notification) -> bool

EmailNotificationStrategy(NotificationStrategy):
- send(user_id: str, notification: Notification) -> bool

PushNotificationStrategy(NotificationStrategy):
- send(user_id: str, notification: Notification) -> bool

SMSNotificationStrategy(NotificationStrategy):
- send(user_id: str, notification: Notification) -> bool

NotificationSystem:
- notification_strategies (List[NotificationStrategy])
- set_notification_strategies(strategies: List[NotificationStrategy]) -> bool
- submit_notification(user_id: str, notification: Notification) -> bool
- notification_processor (NotificationProcessor)
- shutdown() -> None

BlockingQueue:
- queue
- not_empty condition
- not_full condition
- put(Notification)
- get()

NotificationProcessor:
- notification_queue (BlockingQueue[Notification])
- workers (List[Worker])
- process_notifications() -> None
- shutdown() -> None

Worker(threading.Thread):
- notification_processor (NotificationProcessor)
- run() -> None (runs strategy.send(user_id, notification))

"""

# Implementation:

from collections import deque
from abc import ABC, abstractmethod
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Callable, List, Dict
import time
import functools

class Notification:
    def __init__(self,  body: str, user_id: str, subject = None, success_callback: Callable = None, failure_callback: Callable = None):
        self.subject = subject or ""
        self.body = body
        self.user_id = user_id
        self.success_callback = success_callback
        self.failure_callback = failure_callback

class NotificationStrategy(ABC):
    @abstractmethod
    def send(self, user_id: str, notification: Notification) -> bool:
        pass

class NotificationStrategyWithRetry(NotificationStrategy):
    def __init__(self, max_retries: int = 3, delay: int = 1):
        self.max_retries = max_retries
        self.delay = delay

    @abstractmethod
    def send(self, user_id: str, notification: Notification) -> bool:
        pass

    def send_with_retry(self, notification: Notification) -> bool:
        for _ in range(self.max_retries):
            if self.send(notification):
                return True
            print(f"Sending notification to {notification.user_id} failed, retrying...")
            time.sleep(self.delay)
        return False

class EmailNotificationStrategy(NotificationStrategyWithRetry):
    def send(self, notification: Notification) -> bool:
        print(f"Sending email notification to {notification.user_id}: {notification.body}")
        return True

class PushNotificationStrategy(NotificationStrategyWithRetry):
    def send(self, notification: Notification) -> bool:
        print(f"Sending push notification to {notification.user_id}: {notification.body}")
        return False

class SMSNotificationStrategy(NotificationStrategyWithRetry):
    def send(self, notification: Notification) -> bool:
        print(f"Sending SMS notification to {notification.user_id}: {notification.body}")
        return True

class BlockingQueue:
    def __init__(self, capacity: int):
        self.queue = deque()
        self.lock = threading.Lock()
        self.not_empty = threading.Condition(self.lock)
        self.not_full = threading.Condition(self.lock)
        self.capacity = capacity

    def put(self, item):
        with self.not_full:
            while len(self.queue) >= self.capacity:
                self.not_full.wait()
            self.queue.append(item)
            self.not_empty.notify()

    def get(self):
        with self.not_empty:
            while len(self.queue) == 0:
                self.not_empty.wait()
            item = self.queue.popleft()
            self.not_full.notify()
            return item

class Worker(threading.Thread):
    def __init__(self, notification_processor):
        super().__init__()
        self.notification_processor = notification_processor

    def run(self):
        while True:
            notification = self.notification_processor.notification_queue.get()
            if notification is None:
                break
            self.notification_processor.process_notification(notification)

class NotificationProcessor:
    def __init__(self, notification_system, thread_count: int = 10):
        self.notification_system = notification_system
        self.notification_queue = BlockingQueue(100)
        self.workers = []
        self.shutdown_ev = threading.Event()
        self.init_ev = threading.Event()
        self._init(thread_count)

    def _init(self, thread_count: int):
        for _ in range(thread_count):
            worker = Worker(self)
            worker.start()
            self.workers.append(worker)
        self.init_ev.set()

    def submit_notification(self, notification: Notification):
        self.notification_queue.put(notification)

    def process_notification(self, notification: Notification):
        self.init_ev.wait()
        if not self.notification_system.strategies:
            return False

        results: Dict[str, bool] = {}

        with ThreadPoolExecutor(max_workers=len(self.notification_system.strategies)) as executor:
            future_to_strategy = {
                executor.submit(strategy.send_with_retry, notification): strategy.__class__.__name__
                for strategy in self.notification_system.strategies
            }

            for future in as_completed(future_to_strategy):
                strategy_name = future_to_strategy[future]
                try:
                    result = future.result()
                    results[strategy_name] = result
                    if not result:
                        print(f"Strategy {strategy_name} failed to deliver notification to {notification.user_id}")
                    else:
                        print(f"Strategy {strategy_name} delivered notification to {notification.user_id}")
                except Exception as e:
                    print(f"Strategy {strategy_name} raised exception: {e}")
                    results[strategy_name] = False

        all_success = all(results.values())
        any_success = any(results.values())

        if any_success and notification.success_callback:
            notification.success_callback(notification)
        if not all_success and notification.failure_callback:
            notification.failure_callback(notification)

    def shutdown(self):
        self.init_ev.wait()
        self.shutdown_ev.set()
        for _ in range(len(self.workers)):
            self.notification_queue.put(None)
        for worker in self.workers:
            worker.join()

class NotificationSystem:
    def __init__(self):
        self.notification_processor = NotificationProcessor(self,thread_count=10)
        self.strategies = []

    def set_strategies(self, strategies):
        self.strategies = strategies

    def submit_notification(self, notification: Notification):
        self.notification_processor.submit_notification(notification)

    def shutdown(self):
        self.notification_processor.shutdown()

def main():
    notification_system = NotificationSystem()
    notification_system.set_strategies([EmailNotificationStrategy(), PushNotificationStrategy(), SMSNotificationStrategy()])

    def success_callback(notification: Notification):
        print(f"[SUCCESS] At least one channel delivered to {notification.user_id}")

    def failure_callback(notification: Notification):
        print(f"[PARTIAL FAILURE] Some channels failed for {notification.user_id}")

    notification = Notification(
        body="Hello, world!",
        user_id="user_123",
        subject="Test Notification",
        success_callback=success_callback,
        failure_callback=failure_callback
    )
    notification_system.submit_notification(notification)
    time.sleep(5)
    notification_system.shutdown()

if __name__ == "__main__":
    main()


"""
===================================================================================
FOLLOW-UP: BULK NOTIFICATIONS
===================================================================================

Q: "How would you extend this system to handle bulk notifications efficiently?"

ANSWER FRAMEWORK:
-----------------

1. CLARIFYING QUESTIONS I'D ASK:
   - What's the expected volume? (1K, 1M, 100M notifications?)
   - Latency requirements? (Real-time vs eventually delivered)
   - Are all notifications identical or personalized?
   - Priority levels? (Urgent alerts vs marketing campaigns)
   - Delivery guarantees? (At-least-once, exactly-once)

2. KEY CHALLENGES WITH BULK:
   - Memory pressure: Can't hold millions of notifications in memory
   - Rate limiting: External providers (Twilio, SendGrid) have API limits
   - Backpressure: What if producers are faster than consumers?
   - Partial failures: Some succeed, some fail - how to track?
   - Idempotency: Retries shouldn't send duplicate notifications

3. DESIGN CHANGES:

   a) BATCHING:
      - Group notifications into batches (e.g., 100-1000 per batch)
      - Process batch as a unit, reduces overhead
      - BulkNotification class with List[Notification]
      
   b) PERSISTENT QUEUE (instead of in-memory BlockingQueue):
      - Use Kafka/RabbitMQ/Redis Streams for durability
      - Survives system crashes, enables replay
      - Natural backpressure handling
      
   c) RATE LIMITER:
      - Token bucket or sliding window per provider
      - Respect external API limits (e.g., 100 req/sec for Twilio)
      - Graceful degradation when limits hit
      
   d) PARTITIONING:
      - Partition by user_id hash for ordering guarantees
      - Partition by priority for urgent-first processing
      - Enables horizontal scaling
      
   e) PROGRESS TRACKING:
      - Store batch status in DB (pending, processing, completed, failed)
      - Enable resume from failure point
      - Dashboard for monitoring bulk campaigns

4. ARCHITECTURE EVOLUTION:

   Current (Single Node):
   ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
   │   Producer  │ --> │ BlockingQ   │ --> │   Workers   │
   └─────────────┘     └─────────────┘     └─────────────┘

   Bulk-Ready (Distributed):
   ┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
   │  API/Batch  │ --> │   Kafka     │ --> │  Workers    │ --> │  Providers  │
   │  Ingestion  │     │  Partitions │     │  (N pods)   │     │  (rate ltd) │
   └─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
                              │
                              v
                       ┌─────────────┐
                       │  Status DB  │ (tracking, idempotency)
                       └─────────────┘

5. CODE-LEVEL CHANGES (High-level):

   class BulkNotificationRequest:
       def __init__(self, notifications: List[Notification], batch_id: str):
           self.notifications = notifications
           self.batch_id = batch_id
           self.created_at = datetime.now()

   class NotificationProcessor:
       def __init__(self, ...):
           self.rate_limiter = TokenBucketRateLimiter(rate=100, capacity=1000)
           self.status_store = NotificationStatusStore()  # Redis/DB
       
       def process_bulk(self, bulk_request: BulkNotificationRequest):
           for notification in bulk_request.notifications:
               self.rate_limiter.acquire()  # Block if rate exceeded
               
               if self.status_store.is_processed(notification.id):
                   continue  # Idempotency check
               
               self.submit_notification(notification)
               self.status_store.mark_processing(notification.id)

6. TRADE-OFFS TO DISCUSS:
   
   | Approach           | Pros                      | Cons                    |
   |--------------------|---------------------------|-------------------------|
   | In-memory queue    | Fast, simple              | Data loss on crash      |
   | Kafka              | Durable, scalable         | Operational complexity  |
   | Batch processing   | Efficient, trackable      | Higher latency          |
   | Real-time stream   | Low latency               | Harder to track bulk    |

7. METRICS I'D MONITOR:
   - Throughput: notifications/sec processed
   - Latency: p50, p95, p99 delivery time
   - Success rate: % delivered per channel
   - Queue depth: backlog size (early warning)
   - Rate limit hits: per provider

This answer shows: systems thinking, scalability awareness, trade-off analysis,
and practical implementation knowledge.
===================================================================================
"""