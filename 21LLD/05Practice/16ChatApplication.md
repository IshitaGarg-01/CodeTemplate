# Chat Application Workflow

## 1. Setup

```mermaid
flowchart LR
    Caller[User] --> App[ChatApplication]
    App --> Users[UserService creates users]
    App --> Chats[ChatService creates direct or group chat]
    Chats --> Chat[Chat stores participants]
```

## 2. Send a Message

```mermaid
flowchart LR
    Sender[Sender] --> App[ChatApplication]
    App --> Service[MessageService]
    Service -->|check sender is in chat| Chat[Chat]
    Service -->|create and store| Message[Message with sequence number]
    Service --> Observer[Notify ChatObserver]
```

## 3. Read History

```mermaid
flowchart LR
    User --> App[ChatApplication]
    App --> Service[MessageService]
    Service -->|get messages in sequence order| Chat[Chat history]
    Chat --> User
```

`ChatApplication` is the entry point. `UserService` manages users, `ChatService` manages chats, and `MessageService` sends messages and loads history.

Open this Markdown file and use **Markdown: Open Preview to the Side** in VS Code to render the diagram.
