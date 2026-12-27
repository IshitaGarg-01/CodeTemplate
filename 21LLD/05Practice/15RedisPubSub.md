# Redis Pub/Sub Design

## Message Publishing and Delivery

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

## Subscription Setup

```mermaid
flowchart LR
    Subscriber -->|register| Broker[PubSubBroker]
    Broker --> Manager[SubscriptionManager]
    Subscriber -->|subscribe to topic| Broker
    Broker -->|find or create| Topic
    Topic -->|store subscriber| Subscriber
```
