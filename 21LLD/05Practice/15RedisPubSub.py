"""
Redis PubSub is a messaging pattern that allows you to publish and subscribe to messages.

Primary Requirements:
- Multiple publishers and subscribers for a single topic.
- Ordering of messages should be preserved.
- Asynchronous message delivery.
- Manually adjustable message delivery guarantees.
- Dynamic subscription management.

Out of Scope:
- Persistence (messages are ephemeral like real Redis PubSub)
- Pattern-based subscriptions (PSUBSCRIBE)
- Clustering/Sharding

Class Design:

Message:
- id (str)
- topic (str)
- payload (Any)
- timestamp (datetime)
- publisher_id (str)

MessageHandler(ABC):
- handle(message: Message) -> bool

Topic:
- name (str)
- subscribers (Dict[subscriber_id, Subscriber])
- lock (threading.Lock)
- subscribe(subscriber) -> bool
- unsubscribe(subscriber_id) -> bool

Publisher:
- id (str)
- broker (PubSubBroker)
- publish(topic_name, payload) -> Message

Subscriber:
- id (str)
- name (str)
- handler (MessageHandler)
- subscriptions (Set[str])  # topic names
- on_message(message: Message) -> bool

SubscriptionManager:
- topics (Dict[topic_name, Topic])
- subscribers (Dict[subscriber_id, Subscriber])
- lock (threading.Lock)
- create_topic(name) -> Topic
- delete_topic(name) -> bool
- get_topic(name) -> Topic
- subscribe(subscribe, topic_name) -> bool
- unsubscribe(subscriber, topic_name) -> bool


Message publishing and delivery flow:
```mermaid
flowchart LR
    Publisher -->|publish topic and payload| Broker[PubSubBroker]
    Broker -->|find topic| Manager[SubscriptionManager]
    Manager --> Topic
    Broker -->|create Message| Message
    Broker -->|submit topic and message| Dispatcher[MessageDispatcher]
    Dispatcher --> Queue[BlockingQueue]
    Queue --> Worker
    Worker --> Strategy{DispatchStrategy}
    Strategy --> Subscriber
    Subscriber --> Handler[MessageHandler]
```

Subscription setup flow:
```mermaid
flowchart LR
    Subscriber -->|register| Broker[PubSubBroker]
    Broker --> Manager[SubscriptionManager]
    Subscriber -->|subscribe to topic| Broker
    Broker -->|find or create| Topic
    Topic -->|store subscriber| Subscriber
```
Worker(threading.Thread):
- message_dispatcher (MessageDispatcher)
- run() -> None (runs message_dispatcher.dispatch(topic, message))

BlockingQueue:
- queue[Tuple[Topic, Message]]
- not_empty condition
- not_full condition
- put(item: Tuple[Topic, Message])
- get() -> Tuple[Topic, Message]

MessageDispatcher:
- workers (List[Worker])
- dispatch_queue (BlockingQueue)
- submit(topic, message) -> None
- dispatch_strategy (DispatchStrategy)
- set_dispatch_strategy(dispatch_strategy: DispatchStrategy) -> bool
- dispatch(topic, message) -> None
- shutdown() -> None

DispatchStrategy(ABC):
- dispatch(topic, message) -> None

AtmostOnceDispatchStrategy(DispatchStrategy):
- dispatch(topic, message) -> None

AtleastOnceDispatchStrategy(DispatchStrategy):
- dispatch(topic, message) -> None

PubSubBroker:
- subscription_manager (SubscriptionManager)
- dispatcher (MessageDispatcher)
- message_counter (int)
- create_topic(name) -> Topic
- publish(publisher_id, topic_name, payload) -> None
- subscribe(subscriber, topic_name) -> bool
- unsubscribe(subscriber_id, topic_name) -> bool
- get_subscriber_count(topic_name) -> int




################################################################################
# The above design is not complete and needs to be improved.                   #
# There is a single instance of the PubSubBroker with a single dispatcher.     #
#                                                                              #
#    All Topics → Single MessageDispatcher → Single BlockingQueue → N Workers  #
#                                                                              #
# There can be partitioning of topics into different dispatchers.              #
# Topic A → Dispatcher A → Queue A → Workers A                                 #
# Topic B → Dispatcher B → Queue B → Workers B                                 #
# Topic C → Dispatcher C → Queue C → Workers C                                 #
#                                                                              #
# Moreover to scale the system, we can do load balancing with multiple brokers #
# as well, partitioned based on topics.                                        #
#                                                                              #
#                    ┌─────────────┐                                           #
#                    │Load Balancer│                                           #
#                    └──────┬──────┘                                           #
#           ┌───────────────┼───────────────┐                                  #
#           ▼               ▼               ▼                                  #
#    ┌─────────────┐ ┌─────────────┐ ┌─────────────┐                           #
#    │  Broker 1   │ │  Broker 2   │ │  Broker 3   │                           #
#    │ Topics A-H  │ │ Topics I-P  │ │ Topics Q-Z  │                           #
#    └─────────────┘ └─────────────┘ └─────────────┘                           #
#                                                                              #
################################################################################



"""

from abc import ABC, abstractmethod
from enum import Enum
from datetime import datetime
from typing import Any, Dict, Set, List, Optional, Callable
from collections import deque
from concurrent.futures import ThreadPoolExecutor, Future
import threading
import time
import uuid

class Message:
    def __init__(self, id: str, topic: str, payload: Any, publisher_id: str):
        self.id = id
        self.topic = topic
        self.payload = payload
        self.publisher_id = publisher_id
        self.timestamp = datetime.now()

    def __repr__(self):
        return f"Message(id={self.id}, topic={self.topic}, payload={self.payload})"


class MessageHandler(ABC):
    @abstractmethod
    def handle(self, message: Message) -> bool:
        """Process the message. Return True if successful, False otherwise."""
        pass


class PrintMessageHandler(MessageHandler):
    def __init__(self, prefix: str = ""):
        self.prefix = prefix

    def handle(self, message: Message) -> bool:
        print(f"{self.prefix}[{message.topic}] Received: {message.payload}")
        return True

class Subscriber:
    def __init__(self, id: str, name: str, handler: MessageHandler = None):
        self.id = id
        self.name = name
        self.handler = handler
        self.subscriptions: Set[str] = set()
        self.lock = threading.Lock()

    def add_subscription(self, topic_name: str):
        with self.lock:
            self.subscriptions.add(topic_name)

    def remove_subscription(self, topic_name: str):
        with self.lock:
            self.subscriptions.discard(topic_name)

    def get_subscriptions(self) -> Set[str]:
        with self.lock:
            return self.subscriptions.copy()

    def on_message(self, message: Message) -> bool:
        if self.handler is None:
            return False
        return self.handler.handle(message) # diff message handler can be used for different subscribers, like one subscriber can have a handler that prints the message, another can have a handler that logs it to a file, etc.

class Publisher:
    def __init__(self, id: str, broker: "PubSubBroker"):
        self.id = id
        self.broker = broker

    def publish(self, topic_name: str, payload: Any) -> Optional[Message]:
        return self.broker.publish(self.id, topic_name, payload)

class Topic:
    def __init__(self, name: str):
        self.name = name
        self.subscribers: Dict[str, Subscriber] = {}
        self.lock = threading.Lock()

    def subscribe(self, subscriber: Subscriber) -> bool:
        with self.lock:
            if subscriber.id in self.subscribers:
                return False
            self.subscribers[subscriber.id] = subscriber
            subscriber.add_subscription(self.name)
            return True

    def unsubscribe(self, subscriber_id: str) -> bool:
        with self.lock:
            if subscriber_id not in self.subscribers:
                return False
            subscriber = self.subscribers.pop(subscriber_id)
            subscriber.remove_subscription(self.name)
            return True

    def get_subscribers(self) -> List[Subscriber]:
        with self.lock:
            return list(self.subscribers.values())

    def get_subscriber_count(self) -> int:
        with self.lock:
            return len(self.subscribers)


class SubscriptionManager:
    def __init__(self):
        self.topics: Dict[str, Topic] = {}
        self.subscribers: Dict[str, Subscriber] = {}
        self.topics_lock = threading.Lock()
        self.subscribers_lock = threading.Lock()

    def create_topic(self, name: str) -> Topic:
        with self.topics_lock:
            if name not in self.topics:
                self.topics[name] = Topic(name)
            return self.topics[name]

    def get_topic(self, name: str) -> Optional[Topic]:
        with self.topics_lock:
            return self.topics.get(name)

    def delete_topic(self, name: str) -> bool:
        with self.topics_lock:
            if name not in self.topics:
                return False
            topic = self.topics.pop(name)
            for subscriber in topic.get_subscribers():
                subscriber.remove_subscription(name)
            return True

    def get_all_topics(self) -> List[str]:
        with self.topics_lock:
            return list(self.topics.keys())

    def register_subscriber(self, subscriber: Subscriber) -> bool:
        with self.subscribers_lock:
            if subscriber.id in self.subscribers:
                return False
            self.subscribers[subscriber.id] = subscriber
            return True

    def get_subscriber(self, subscriber_id: str) -> Optional[Subscriber]:
        with self.subscribers_lock:
            return self.subscribers.get(subscriber_id)

    def unregister_subscriber(self, subscriber_id: str) -> bool:
        with self.subscribers_lock:
            if subscriber_id not in self.subscribers:
                return False
            subscriber = self.subscribers.pop(subscriber_id)

        for topic_name in subscriber.get_subscriptions():
            topic = self.get_topic(topic_name)
            if topic:
                topic.unsubscribe(subscriber_id)
        return True

class DispatchStrategy(ABC):
    @abstractmethod
    def dispatch(self, topic: Topic, message: Message) -> None:
        pass

class AtmostOnceDispatchStrategy(DispatchStrategy):
    def dispatch(self, topic: Topic, message: Message) -> None:
        for subscriber in topic.get_subscribers():
            subscriber.on_message(message)

class AtleastOnceDispatchStrategy(DispatchStrategy):
    def dispatch(self, topic: Topic, message: Message) -> None:
        for subscriber in topic.get_subscribers():
            for _ in range(3):
                if subscriber.on_message(message):
                    break
                time.sleep(1)
            else:
                print(f"[DispatchStrategy] Failed to deliver message to {subscriber.name} after 3 attempts")

class BlockingQueue:
    def __init__(self, capacity: int = 100):
        self.queue = deque()
        self.lock = threading.Lock()
        self.not_empty = threading.Condition(self.lock)
        self.not_full = threading.Condition(self.lock)
        self.capacity = capacity

    def put(self, item: Any) -> None:
        with self.not_full:
            while len(self.queue) >= self.capacity:
                self.not_full.wait()
            self.queue.append(item)
            self.not_empty.notify()

    def get(self) -> Any:
        with self.not_empty:
            while len(self.queue) == 0:
                self.not_empty.wait()
            item = self.queue.popleft()
            self.not_full.notify()
            return item

class Worker(threading.Thread):
    def __init__(self, dispatcher: "MessageDispatcher"):
        super().__init__()
        self.dispatcher = dispatcher

    def run(self):
        while True:
            item = self.dispatcher.dispatch_queue.get()
            if item is None:
                break
            self.dispatcher.dispatch(item[0], item[1]) # It could be written more directly with the worker calling the strategy itself, but then delivery logic would live in Worker. Keeping it in MessageDispatcher.dispatch() centralizes that logic and keeps workers simple.

class MessageDispatcher:
    def __init__(self, dispatch_strategy: DispatchStrategy, thread_count: int = 10):
        self.dispatch_strategy = dispatch_strategy
        self.dispatch_queue = BlockingQueue()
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

    def submit(self, topic: Topic, message: Message) -> None:
        self.init_ev.wait()
        if self.shutdown_ev.is_set():
            return False
        self.dispatch_queue.put((topic, message))

    def dispatch(self, topic: Topic, message: Message) -> None:
        self.init_ev.wait()
        self.dispatch_strategy.dispatch(topic, message)

    def set_dispatch_strategy(self, dispatch_strategy: DispatchStrategy) -> bool:
        self.dispatch_strategy = dispatch_strategy
        return True

    def shutdown(self):
        self.shutdown_ev.set()
        for _ in range(len(self.workers)):
            self.dispatch_queue.put(None)
        for worker in self.workers:
            worker.join()


class PubSubBroker:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, *args, **kwargs):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
            return cls._instance

    def __init__(
        self,
        dispatch_strategy: DispatchStrategy = None,
        thread_count: int = 10
    ):
        if hasattr(self, '_initialized'):
            return
        self._initialized = True
        self.dispatch_strategy = dispatch_strategy
        if self.dispatch_strategy is None:
            self.dispatch_strategy = AtleastOnceDispatchStrategy()

        self.subscription_manager = SubscriptionManager()
        self.topic_dispatcher : Dict[str, MessageDispatcher] = {}

        self._message_counter = 0
        self._counter_lock = threading.Lock()

    def _generate_message_id(self) -> str:
        with self._counter_lock:
            self._message_counter += 1
            return f"msg_{self._message_counter}"

    def create_topic(self, name: str) -> Topic:
        topic = self.subscription_manager.create_topic(name)
        if name not in self.topic_dispatcher:
            self.topic_dispatcher[name] = MessageDispatcher(
                dispatch_strategy=self.dispatch_strategy,
                thread_count=3
            )
        return topic

    def delete_topic(self, name: str) -> bool:
        return self.subscription_manager.delete_topic(name)

    def get_topics(self) -> List[str]:
        return self.subscription_manager.get_all_topics()

    def register_subscriber(self, subscriber: Subscriber) -> bool:
        return self.subscription_manager.register_subscriber(subscriber)

    def unregister_subscriber(self, subscriber_id: str) -> bool:
        return self.subscription_manager.unregister_subscriber(subscriber_id)

    def subscribe(self, subscriber_id: str, topic_name: str) -> bool:
        """Subscribe a registered subscriber to a topic"""
        subscriber = self.subscription_manager.get_subscriber(subscriber_id)
        if not subscriber:
            print(f"[Broker] Subscriber {subscriber_id} not found")
            return False

        topic = self.subscription_manager.get_topic(topic_name)
        if not topic:
            topic = self.create_topic(topic_name)

        return topic.subscribe(subscriber)

    def unsubscribe(self, subscriber_id: str, topic_name: str) -> bool:
        """Unsubscribe from a topic"""
        topic = self.subscription_manager.get_topic(topic_name)
        if not topic:
            return False
        return topic.unsubscribe(subscriber_id)

    def publish(self, publisher_id: str, topic_name: str, payload: Any) -> Optional[Message]:
        """Publish a message to a topic"""
        topic = self.subscription_manager.get_topic(topic_name)
        if not topic:
            print(f"[Broker] Topic '{topic_name}' does not exist. Creating it.")
            topic = self.create_topic(topic_name)

        message = Message(
            id=self._generate_message_id(),
            topic=topic_name,
            payload=payload,
            publisher_id=publisher_id
        )

        subscriber_count = topic.get_subscriber_count()
        print(f"[Broker] Publishing to '{topic_name}' ({subscriber_count} subscribers): {payload}")

    #   each topic has its own dispatcher to handle message delivery to subscribers which is created when the topic is created. The dispatcher uses a blocking queue to manage messages and worker threads to process them asynchronously.₹
        self.topic_dispatcher[topic_name].submit(topic, message)

    def get_subscriber_count(self, topic_name: str) -> int:
        topic = self.subscription_manager.get_topic(topic_name)
        return topic.get_subscriber_count() if topic else 0

    def shutdown(self):
        for dispatcher in self.topic_dispatcher.values():
            dispatcher.shutdown()

    @classmethod
    def reset_instance(cls):
        """Reset singleton for testing"""
        with cls._lock:
            cls._instance = None


def create_subscriber(name: str, handler: MessageHandler, broker: PubSubBroker) -> Subscriber:
    """Factory function to create and register a subscriber"""
    subscriber = Subscriber(
        id=f"sub_{uuid.uuid4().hex[:8]}",
        name=name,
        handler=handler
    )
    broker.register_subscriber(subscriber)
    return subscriber


if __name__ == "__main__":
    PubSubBroker.reset_instance()

    print("=" * 60)
    print("Redis PubSub LLD Demo")
    print("=" * 60)

    broker = PubSubBroker(
        dispatch_strategy=AtleastOnceDispatchStrategy(),
        thread_count=10
    )

    broker.create_topic("news")
    broker.create_topic("sports")
    broker.create_topic("tech")

    class FailingHandler(MessageHandler):
        def __init__(self, name: str, fail_count: int = 0):
            self.name = name
            self.fail_count = fail_count
            self.attempts = 0

        def handle(self, message: Message) -> bool:
            self.attempts += 1
            if self.attempts <= self.fail_count:
                print(f"  [{self.name}] Simulating failure (attempt {self.attempts})")
                return False
            print(f"  [{self.name}] Processed: {message.payload}")
            return True

    alice = create_subscriber("Alice", PrintMessageHandler(prefix="  "), broker)
    bob = create_subscriber("Bob", PrintMessageHandler(prefix="  "), broker)
    charlie = create_subscriber("Charlie", FailingHandler("Charlie", fail_count=2), broker)

    broker.subscribe(alice.id, "news")
    broker.subscribe(alice.id, "tech")
    broker.subscribe(bob.id, "news")
    broker.subscribe(bob.id, "sports")
    broker.subscribe(charlie.id, "tech")

    print(f"\nTopics: {broker.get_topics()}")
    print(f"News subscribers: {broker.get_subscriber_count('news')}")
    print(f"Tech subscribers: {broker.get_subscriber_count('tech')}")

    print("\n" + "-" * 60)
    print("Publishing messages...")
    print("-" * 60)

    news_publisher = Publisher("pub_news", broker)
    tech_publisher = Publisher("pub_tech", broker)

    news_publisher.publish("news", "Breaking: Major event happened!")
    tech_publisher.publish("tech", "New Python version released!")
    news_publisher.publish("sports", "Team wins championship!")

    time.sleep(3)

    print("\n" + "-" * 60)
    print("Unsubscribing Bob from news...")
    print("-" * 60)

    broker.unsubscribe(bob.id, "news")
    print(f"News subscribers after unsubscribe: {broker.get_subscriber_count('news')}")

    news_publisher.publish("news", "This message won't reach Bob")

    time.sleep(1)

    print("\n" + "-" * 60)
    print("Subscriber's active subscriptions:")
    print("-" * 60)
    print(f"  Alice: {alice.get_subscriptions()}")
    print(f"  Bob: {bob.get_subscriptions()}")
    print(f"  Charlie: {charlie.get_subscriptions()}")

    broker.shutdown()
    print("\n" + "=" * 60)
    print("Demo completed!")
    print("=" * 60)

