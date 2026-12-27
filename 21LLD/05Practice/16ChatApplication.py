"""
Chat application is an application that allows users to chat with each other.

Primary Requirements:
- Capable of individual as well as group chat.
- Non editable messages for now.
- Chat history must be stored.
- Read receipt for messages not required.
- Order of messages should be preserved.

Out of Scope:
- Real-time push notifications (WebSocket)
- Message encryption
- Media/file sharing
- Message editing/deletion

Class Design:

Message:
- id (str)
- content (str)
- sender_id (str)
- chat_id (str)
- timestamp (datetime)
- seq_num (int)

Chat (Abstract):
- id (str)
- participants (Set[UserId])
- messages (List[Message])
- created_at (datetime)
- add_message(message) -> bool
- get_messages(limit, before_seq) -> List[Message]
- get_last_seq_num() -> int

DirectChat(Chat):
- Two participants only

GroupChat(Chat):
- name (str)
- admin_id (str)
- add_participant(user_id) -> bool
- remove_participant(user_id) -> bool

User:
- id (str)
- name (str)
- chat_ids (Set[ChatId])

UserService:
- users (Dict[UserId, User])
- create_user(name) -> User
- get_user(user_id) -> User

ChatService:
- chats (Dict[ChatId, Chat])
- user_chats (Dict[UserId, Set[ChatId]])  # index for fast lookup
- create_direct_chat(user1_id, user2_id) -> Chat
- create_group_chat(name, admin_id, participant_ids) -> Chat
- get_chat(chat_id) -> Chat
- get_user_chats(user_id) -> List[Chat]

MessageService:
- message_counter (int)
- send_message(sender_id, chat_id, content) -> Message
- get_messages(chat_id, limit, before_seq) -> List[Message]

# Observer design pattern- allows objects to be notified of changes in the system.
ChatObserver (ABC):
- on_message(chat_id, message) -> None

# Facade design pattern- simple front door for the complex subsystem of chat application. It gives caller easy interface to interact with the system without exposing the underlying complexity.
ChatApplication (Facade):
- user_service
- chat_service
- message_service
- observers (List[ChatObserver])
- All high-level operations

"""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, Set, List, Optional
from enum import Enum
import threading
import uuid


class Message:
    def __init__(self, id: str, content: str, sender_id: str, chat_id: str, seq_num: int):
        self.id = id
        self.content = content
        self.sender_id = sender_id
        self.chat_id = chat_id
        self.seq_num = seq_num
        self.timestamp = datetime.now()

    def __repr__(self):
        return f"Message(seq={self.seq_num}, sender={self.sender_id}, content='{self.content[:20]}...')"


class ChatType(Enum):
    DIRECT = 1
    GROUP = 2


class Chat(ABC):
    def __init__(self, id: str, chat_type: ChatType):
        self.id = id
        self.chat_type = chat_type
        self.participants: Set[str] = set()
        self.messages: List[Message] = []
        self.created_at = datetime.now()
        # Each chat numbers its own messages so history has a stable order.
        self._seq_counter = 0
        self._lock = threading.Lock()

    def add_message(self, message: Message) -> bool:
        with self._lock:
            self.messages.append(message)
            return True

    def get_next_seq_num(self) -> int:
        with self._lock:
            # Locking makes assigning the next number safe if sends happen concurrently.
            self._seq_counter += 1
            return self._seq_counter

    def get_last_seq_num(self) -> int:
        with self._lock:
            return self._seq_counter

    def get_messages(self, limit: int = 50, before_seq: Optional[int] = None) -> List[Message]:
        with self._lock:
            if before_seq is None:
                return self.messages[-limit:]

            filtered = [m for m in self.messages if m.seq_num < before_seq]
            return filtered[-limit:]

    def is_participant(self, user_id: str) -> bool:
        return user_id in self.participants

    @abstractmethod
    def get_display_name(self, for_user_id: str) -> str:
        pass


class DirectChat(Chat):
    def __init__(self, id: str, user1_id: str, user2_id: str):
        super().__init__(id, ChatType.DIRECT)
        self.participants = {user1_id, user2_id}

    def get_display_name(self, for_user_id: str) -> str:
        other_user = (self.participants - {for_user_id}).pop()
        return f"Chat with {other_user}"


class GroupChat(Chat):
    def __init__(self, id: str, name: str, admin_id: str, participant_ids: Set[str]):
        super().__init__(id, ChatType.GROUP)
        self.name = name
        self.admin_id = admin_id
        self.participants = participant_ids.copy()
        self.participants.add(admin_id)

    def get_display_name(self, for_user_id: str) -> str:
        return self.name

    def add_participant(self, user_id: str, by_user_id: str) -> bool:
        if by_user_id != self.admin_id:
            return False
        with self._lock:
            self.participants.add(user_id)
            return True

    def remove_participant(self, user_id: str, by_user_id: str) -> bool:
        if by_user_id != self.admin_id and by_user_id != user_id:
            return False
        if user_id == self.admin_id:
            return False
        with self._lock:
            self.participants.discard(user_id)
            return True


class User:
    def __init__(self, id: str, name: str):
        self.id = id
        self.name = name
        self.chat_ids: Set[str] = set()
        self._lock = threading.Lock()

    def add_chat(self, chat_id: str):
        with self._lock:
            self.chat_ids.add(chat_id)

    def remove_chat(self, chat_id: str):
        with self._lock:
            self.chat_ids.discard(chat_id)

    def get_chat_ids(self) -> Set[str]:
        with self._lock:
            return self.chat_ids.copy()


class UserService:
    def __init__(self):
        self.users: Dict[str, User] = {}
        self._lock = threading.Lock()
        self._counter = 0

    def create_user(self, name: str) -> User:
        with self._lock:
            self._counter += 1
            user_id = f"user_{self._counter}"
            user = User(user_id, name)
            self.users[user_id] = user
            return user

    def get_user(self, user_id: str) -> Optional[User]:
        return self.users.get(user_id)

    def get_all_users(self) -> List[User]:
        return list(self.users.values())


class ChatService:
    def __init__(self):
        self.chats: Dict[str, Chat] = {}
        # A frozenset makes the pair order-independent: (A, B) is the same chat as (B, A).
        self.direct_chat_index: Dict[frozenset, str] = {}
        self._lock = threading.Lock()
        self._counter = 0

    def _generate_chat_id(self) -> str:
        self._counter += 1
        return f"chat_{self._counter}"

    def create_direct_chat(self, user1_id: str, user2_id: str) -> Optional[DirectChat]:
        key = frozenset({user1_id, user2_id})

        with self._lock:
            if key in self.direct_chat_index:
                # Reuse the existing direct chat instead of creating a duplicate.
                return self.chats[self.direct_chat_index[key]]

            chat_id = self._generate_chat_id()
            chat = DirectChat(chat_id, user1_id, user2_id)
            self.chats[chat_id] = chat
            self.direct_chat_index[key] = chat_id
            return chat

    def create_group_chat(self, name: str, admin_id: str, participant_ids: Set[str]) -> GroupChat:
        with self._lock:
            chat_id = self._generate_chat_id()
            chat = GroupChat(chat_id, name, admin_id, participant_ids)
            self.chats[chat_id] = chat
            return chat

    def get_chat(self, chat_id: str) -> Optional[Chat]:
        return self.chats.get(chat_id)

    def get_direct_chat(self, user1_id: str, user2_id: str) -> Optional[DirectChat]:
        key = frozenset({user1_id, user2_id})
        chat_id = self.direct_chat_index.get(key)
        if chat_id:
            return self.chats.get(chat_id)
        return None


class MessageService:
    def __init__(self, chat_service: ChatService):
        self.chat_service = chat_service
        self._message_counter = 0
        self._lock = threading.Lock()

    def _generate_message_id(self) -> str:
        with self._lock:
            self._message_counter += 1
            return f"msg_{self._message_counter}"

    def send_message(self, sender_id: str, chat_id: str, content: str) -> Optional[Message]:
        chat = self.chat_service.get_chat(chat_id)
        if not chat:
            return None

        if not chat.is_participant(sender_id):
            return None

        seq_num = chat.get_next_seq_num()
        message = Message(
            id=self._generate_message_id(),
            content=content,
            sender_id=sender_id,
            chat_id=chat_id,
            seq_num=seq_num
        )
        chat.add_message(message)
        return message

    def get_messages(self, chat_id: str, limit: int = 50, before_seq: Optional[int] = None) -> List[Message]:
        chat = self.chat_service.get_chat(chat_id)
        if not chat:
            return []
        return chat.get_messages(limit, before_seq)


class ChatObserver(ABC):
    @abstractmethod
    def on_message(self, chat_id: str, message: Message) -> None:
        pass


class ConsoleChatObserver(ChatObserver):
    def on_message(self, chat_id: str, message: Message) -> None:
        print(f"[{chat_id}] {message.sender_id}: {message.content}")


class ChatApplication:
    """Facade: the simple API callers use to coordinate the underlying services."""

    def __init__(self):
        self.user_service = UserService()
        self.chat_service = ChatService()
        self.message_service = MessageService(self.chat_service)
        self.observers: List[ChatObserver] = []

    def add_observer(self, observer: ChatObserver):
        self.observers.append(observer)

    def _notify_observers(self, chat_id: str, message: Message):
        # Notify listeners only after MessageService has successfully stored the message.
        for observer in self.observers:
            observer.on_message(chat_id, message)

    def create_user(self, name: str) -> User:
        return self.user_service.create_user(name)

    def get_user(self, user_id: str) -> Optional[User]:
        return self.user_service.get_user(user_id)

    def start_direct_chat(self, user1_id: str, user2_id: str) -> Optional[Chat]:
        user1 = self.user_service.get_user(user1_id)
        user2 = self.user_service.get_user(user2_id)

        if not user1 or not user2:
            return None

        chat = self.chat_service.create_direct_chat(user1_id, user2_id)
        if chat:
            user1.add_chat(chat.id)
            user2.add_chat(chat.id)
        return chat

    def create_group_chat(self, name: str, admin_id: str, participant_ids: List[str]) -> Optional[Chat]:
        admin = self.user_service.get_user(admin_id)
        if not admin:
            return None

        valid_participants = set()
        for uid in participant_ids:
            if self.user_service.get_user(uid):
                valid_participants.add(uid)

        chat = self.chat_service.create_group_chat(name, admin_id, valid_participants)

        for uid in chat.participants:
            user = self.user_service.get_user(uid)
            if user:
                user.add_chat(chat.id)

        return chat

    def send_message(self, sender_id: str, chat_id: str, content: str) -> Optional[Message]:
        message = self.message_service.send_message(sender_id, chat_id, content)
        if message:
            self._notify_observers(chat_id, message)
        return message

    def get_chat_history(self, chat_id: str, limit: int = 50) -> List[Message]:
        return self.message_service.get_messages(chat_id, limit)

    def get_user_chats(self, user_id: str) -> List[Chat]:
        user = self.user_service.get_user(user_id)
        if not user:
            return []

        chats = []
        for chat_id in user.get_chat_ids():
            chat = self.chat_service.get_chat(chat_id)
            if chat:
                chats.append(chat)
        return chats

    def add_to_group(self, group_id: str, user_id: str, by_user_id: str) -> bool:
        chat = self.chat_service.get_chat(group_id)
        if not chat or chat.chat_type != ChatType.GROUP:
            return False

        user = self.user_service.get_user(user_id)
        if not user:
            return False

        if chat.add_participant(user_id, by_user_id):
            user.add_chat(group_id)
            return True
        return False

    def leave_group(self, group_id: str, user_id: str) -> bool:
        chat = self.chat_service.get_chat(group_id)
        if not chat or chat.chat_type != ChatType.GROUP:
            return False

        if chat.remove_participant(user_id, user_id):
            user = self.user_service.get_user(user_id)
            if user:
                user.remove_chat(group_id)
            return True
        return False


if __name__ == "__main__":
    print("=" * 60)
    print("Chat Application Demo")
    print("=" * 60)

    app = ChatApplication()
    app.add_observer(ConsoleChatObserver())

    print("\n--- Creating Users ---")
    alice = app.create_user("Alice")
    bob = app.create_user("Bob")
    charlie = app.create_user("Charlie")
    david = app.create_user("David")
    print(f"Created: {alice.name}, {bob.name}, {charlie.name}, {david.name}")

    print("\n--- Direct Chat: Alice <-> Bob ---")
    dm_chat = app.start_direct_chat(alice.id, bob.id)
    print(f"Created direct chat: {dm_chat.id}")

    app.send_message(alice.id, dm_chat.id, "Hey Bob! How are you?")
    app.send_message(bob.id, dm_chat.id, "Hi Alice! I'm good, thanks!")
    app.send_message(alice.id, dm_chat.id, "Want to grab coffee later?")

    print("\n--- Group Chat: Project Team ---")
    group_chat = app.create_group_chat(
        name="Project Alpha",
        admin_id=alice.id,
        participant_ids=[bob.id, charlie.id]
    )
    print(f"Created group: {group_chat.name} ({group_chat.id})")
    print(f"Participants: {group_chat.participants}")

    app.send_message(alice.id, group_chat.id, "Welcome to Project Alpha team!")
    app.send_message(bob.id, group_chat.id, "Thanks for adding me!")
    app.send_message(charlie.id, group_chat.id, "Excited to be here!")

    print("\n--- Adding David to Group ---")
    app.add_to_group(group_chat.id, david.id, alice.id)
    print(f"Participants after adding David: {group_chat.participants}")
    app.send_message(david.id, group_chat.id, "Hey everyone, just joined!")

    print("\n--- Chat History ---")
    print(f"\nDirect chat history ({dm_chat.id}):")
    for msg in app.get_chat_history(dm_chat.id):
        print(f"  [{msg.seq_num}] {msg.sender_id}: {msg.content}")

    print(f"\nGroup chat history ({group_chat.id}):")
    for msg in app.get_chat_history(group_chat.id):
        print(f"  [{msg.seq_num}] {msg.sender_id}: {msg.content}")

    print("\n--- Alice's Chats ---")
    for chat in app.get_user_chats(alice.id):
        print(f"  - {chat.get_display_name(alice.id)} ({chat.chat_type.name})")

    print("\n--- Charlie Leaves Group ---")
    app.leave_group(group_chat.id, charlie.id)
    print(f"Participants after Charlie left: {group_chat.participants}")

    print("\n" + "=" * 60)
    print("Demo completed!")
    print("=" * 60)
