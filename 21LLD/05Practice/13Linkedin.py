"""
Linkedin is a social media platform where users can connect with other users, share posts, and interact with other users.

Primary Requirements:
- User should be able to create an account with detailed professional profile (summary, experience, education)
- Users can connect with other users (send connection request, accept connection request)
- User can post a post (text, image, video)
- User can like, comment on a post
- Users can see thier personalized feed
- Search functionality for users.

Core features:
- Profile
- Connection
- Post
- Feed
- Notification
- Search

Out of Scope:
- Messaging
- Jobs
- Premium features (people you may know, Job recommendations, Suggested posts, etc.)

class design:

Profile
- Title (str)
- Summary (str)
- Experience (list[Experience])
- Education (list[Education])
- Skills (list[str])

Experience
- Company (str)
- Title (str)
- StartDate (datetime)
- EndDate (datetime)
- Description (str)

Education
- School (str)
- Degree (str)
- Grade (float)
- StartDate (datetime)
- EndDate (datetime)

User
- ID
- Name (str)
- Profile
- Notifications (list[Notification])

UserManager
- users (dict[UserId, User])
- user_lock (threading.Lock)
- create_user(name: str) -> UserId
- get_user(user_id: UserId) -> User
- get_user_name(user_id: UserId) -> str
- update_user(user_id: UserId, profile: Profile) -> bool
- delete_user(user_id: UserId) -> bool
- get_all_users() -> List[User]

ConnectionStatusEnum(Enum)
- PENDING
- ACCEPTED
- REJECTED

Connection
- ID
- User1 (UserId)
- User2 (UserId)
- ConnectionStatus (Enum)

ConnectionManager
- connections (dict[ConnectionId, Connection])
- user_connections (dict[UserId, List[ConnectionId]])
- connection_lock (threading.Lock)
- add_connection(user1: UserId, user2: UserId) -> bool
- accept_connection(connection: Connection) -> bool
- reject_connection(connection: Connection) -> bool
- get_connection(connection_id: ConnectionId) -> Connection
- get_connections(user_id: UserId) -> List[Connection]

LikeTypeEnum(Enum)
- LIKE
- LOVE
- LAUGH
- CHEERS
- DISLIKE

Content
- ID
- content (str)
- CreatedAt (datetime)
- UpdatedAt (datetime)
- Author (UserId)
- AuthorName (str)

LikeContentMixin
- lock (threading.Lock)
- like_count (int)
- Likes (dict[UserId, LikeTypeEnum])
- like(user_id: UserId, like_type: LikeTypeEnum) -> bool
- unlike(user_id: UserId) -> bool
- get_likes() -> Dict[UserId, LikeTypeEnum]
- get_like_count() -> int

CommentContentMixin
- lock (threading.Lock)
- comment_count (int)
- Comments (dict[CommentId, Comment])
- add_comment(comment: Comment) -> bool
- get_comments() -> Dict[CommentId, Comment]
- get_comment_count() -> int

Post (Content)
- Likes (LikeContentMixin)
- Comments (CommentContentMixin)

Comment (Content)
- Likes (LikeContentMixin)
- ParentPost (Post)

ContentManager
- posts (dict[PostId, Post])
- comments (dict[CommentId, Comment])
- post_lock (threading.Lock)
- comment_lock (threading.Lock)
- add_post(post: Post) -> bool
- get_post(post_id: PostId) -> Post
- get_posts(author_id: UserId) -> List[Post]
- get_all_posts() -> List[Post]
- add_comment(comment: Comment) -> bool
- get_comment(comment_id: CommentId) -> Comment
- get_comments(post_id: PostId) -> List[Comment]
- get_all_comments() -> List[Comment]

FeedManager
- feed (dict[UserId, List[PostId]])
- feed_lock (threading.Lock)
- add_post_to_feed(user_id: UserId, post_id: PostId) -> bool
- get_feed(user_id: UserId) -> List[Post]

NotificationStrategy(ABC):
- notify(user_id: UserId, post_id: PostId) -> bool

EmailNotificationStrategy(NotificationStrategy):
- notify(user_id: UserId, post_id: PostId) -> bool

PushNotificationStrategy(NotificationStrategy):
- notify(user_id: UserId, post_id: PostId) -> bool

NotificationSystem
- notification_strategies (List[NotificationStrategy])
- add_notification_strategy(notification_strategy: NotificationStrategy) -> bool
- notify(user_id: UserId, post_id: PostId) -> bool

SearchStrategy(ABC):
- search(query: str) -> List[Post]

UserSearchStrategy(SearchStrategy):
- search(user_id: UserId) -> List[User]

SearchSystem
- search_strategies (List[SearchStrategy])
- add_search_strategy(search_strategy: SearchStrategy) -> bool
- search(query: str) -> List[Post]

LinkedinService
- user_manager (UserManager)
- connection_manager (ConnectionManager)
- content_manager (ContentManager)
- feed_manager (FeedManager)
- notification_system (NotificationSystem)
- search_system (SearchSystem)
- create_user(name: str) -> UserId
- get_user(user_id: UserId) -> User
- get_user_name(user_id: UserId) -> str
- update_user(user_id: UserId, profile: Profile) -> bool


- add_connection(user1: UserId, user2: UserId) -> bool
- accept_connection(connection: Connection) -> bool
- reject_connection(connection: Connection) -> bool

- add_post(post: Post) -> bool
- get_post(post_id: PostId) -> Post
- add_comment(comment: Comment) -> bool
- get_comment(comment_id: CommentId) -> Comment
- get_comments(post_id: PostId) -> List[Comment]

- get_feed(user_id: UserId) -> List[Post]

- notify(user_id: UserId, post_id: PostId) -> bool
- search(user_name: str) -> List[User]

"""

# Implementation:

from enum import Enum
from datetime import datetime
from abc import ABC, abstractmethod
from typing import List, Dict, Optional, Set
import threading
import heapq


class NotificationTypeEnum(Enum):
    CONNECTION_REQUEST = 1
    CONNECTION_ACCEPTED = 2
    POST_LIKED = 3
    POST_COMMENTED = 4
    NEW_POST = 5


class Notification:
    def __init__(self, id: str, notification_type: NotificationTypeEnum, message: str, from_user_id: str):
        self.id = id
        self.notification_type = notification_type
        self.message = message
        self.from_user_id = from_user_id
        self.created_at = datetime.now()
        self.is_read = False

    def get_id(self):
        return self.id

    def get_type(self):
        return self.notification_type

    def get_message(self):
        return self.message

    def mark_as_read(self):
        self.is_read = True


class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.profile = Profile()
        self.notifications = []

    def get_id(self):
        return self.id

    def get_name(self):
        return self.name

    def get_profile(self):
        return self.profile

    def get_notifications(self):
        return self.notifications

    def add_notification(self, notification: Notification):
        self.notifications.append(notification)
        return True

class Experience:
    def __init__(self, company: str, title: str, start_date: datetime, end_date: datetime, description: str):
        self.company = company
        self.title = title
        self.start_date = start_date
        self.end_date = end_date
        self.description = description

    def get_company(self):
        return self.company

    def get_title(self):
        return self.title

    def get_start_date(self):
        return self.start_date

    def get_end_date(self):
        return self.end_date

    def get_description(self):
        return self.description

class Education:
    def __init__(self, school: str, degree: str, grade: float, start_date: datetime, end_date: datetime):
        self.school = school
        self.degree = degree
        self.grade = grade
        self.start_date = start_date
        self.end_date = end_date

    def get_school(self):
        return self.school

    def get_degree(self):
        return self.degree

    def get_grade(self):
        return self.grade

    def get_start_date(self):
        return self.start_date

    def get_end_date(self):
        return self.end_date

class Profile:
    def __init__(self, title: str = "", summary: str = "", experience: List = None, education: List = None, skills: List = None):
        self.title = title
        self.summary = summary
        self.experience = experience or []
        self.education = education or []
        self.skills = skills or []

    def get_title(self):
        return self.title

    def set_title(self, title: str):
        self.title = title

    def get_summary(self):
        return self.summary

    def set_summary(self, summary: str):
        self.summary = summary

    def get_experience(self):
        return self.experience

    def add_experience(self, experience):
        self.experience.append(experience)

    def get_education(self):
        return self.education

    def add_education(self, education):
        self.education.append(education)

    def get_skills(self):
        return self.skills

    def add_skill(self, skill: str):
        self.skills.append(skill)

class UserManager:
    def __init__(self):
        self.users = {}
        self.users_lock = threading.Lock()

    def create_user(self, user_name: str):
        with self.users_lock:
            user = User(f"user_{len(self.users) + 1}", user_name)
            self.users[user.id] = user
            return user.id

    def get_user(self, user_id: str):
        return self.users.get(user_id)

    def get_user_name(self, user_id: str):
        return self.users.get(user_id).name

    def update_user(self, user_id: str, profile: Profile):
        user = self.users.get(user_id)
        if not user:
            return False
        user.profile = profile
        return True

    def get_all_users(self):
        with self.users_lock:
            return list(self.users.values())

class ConnectionStatusEnum(Enum):
    PENDING = 1
    ACCEPTED = 2
    REJECTED = 3

class Connection:
    _id_counter = 0

    def __init__(self, sender_id: str, receiver_id: str, status: ConnectionStatusEnum = ConnectionStatusEnum.PENDING):
        Connection._id_counter += 1
        self.id = f"conn_{Connection._id_counter}"
        self.sender_id = sender_id
        self.receiver_id = receiver_id
        self.status = status
        self.created_at = datetime.now()

    def get_id(self):
        return self.id

    def get_sender_id(self):
        return self.sender_id

    def get_receiver_id(self):
        return self.receiver_id

    def get_users(self) -> Set[str]:
        return {self.sender_id, self.receiver_id}

    def get_status(self):
        return self.status

    def set_status(self, status: ConnectionStatusEnum):
        self.status = status
        return True

    def involves_user(self, user_id: str) -> bool:
        return user_id in {self.sender_id, self.receiver_id}

    def get_other_user(self, user_id: str) -> str:
        if user_id == self.sender_id:
            return self.receiver_id
        return self.sender_id

class ConnectionManager:
    def __init__(self):
        self.connections = {}
        self.connections_lock = threading.Lock()
        self.user_connections = {}
        self.user_connections_lock = threading.Lock()

    def _get_existing_connection(self, user1_id: str, user2_id: str) -> Optional[Connection]:
        for conn in self.connections.values():
            if conn.get_users() == {user1_id, user2_id}:
                return conn
        return None

    def send_connection_request(self, sender_id: str, receiver_id: str) -> Optional[Connection]:
        if sender_id == receiver_id:
            return None

        with self.connections_lock:
            existing = self._get_existing_connection(sender_id, receiver_id)
            if existing and existing.get_status() in [ConnectionStatusEnum.PENDING, ConnectionStatusEnum.ACCEPTED]:
                return None

            connection = Connection(sender_id, receiver_id)
            self.connections[connection.get_id()] = connection

            if sender_id not in self.user_connections:
                self.user_connections[sender_id] = []
            if receiver_id not in self.user_connections:
                self.user_connections[receiver_id] = []

            return connection

    def accept_connection(self, connection_id: str, user_id: str) -> bool:
        with self.connections_lock:
            connection = self.connections.get(connection_id)
            if not connection:
                return False
            if connection.get_receiver_id() != user_id:
                return False
            if connection.get_status() != ConnectionStatusEnum.PENDING:
                return False

            connection.set_status(ConnectionStatusEnum.ACCEPTED)

            with self.user_connections_lock:
                sender_id = connection.get_sender_id()
                receiver_id = connection.get_receiver_id()

                if sender_id not in self.user_connections:
                    self.user_connections[sender_id] = []
                if receiver_id not in self.user_connections:
                    self.user_connections[receiver_id] = []

                self.user_connections[sender_id].append(connection_id)
                self.user_connections[receiver_id].append(connection_id)

            return True

    def reject_connection(self, connection_id: str, user_id: str) -> bool:
        with self.connections_lock:
            connection = self.connections.get(connection_id)
            if not connection:
                return False
            if connection.get_receiver_id() != user_id:
                return False
            if connection.get_status() != ConnectionStatusEnum.PENDING:
                return False

            connection.set_status(ConnectionStatusEnum.REJECTED)
            return True

    def get_connection(self, connection_id: str) -> Optional[Connection]:
        return self.connections.get(connection_id)

    def get_user_connections(self, user_id: str) -> List[str]:
        with self.user_connections_lock:
            connection_ids = self.user_connections.get(user_id, [])
            connected_users = []
            for conn_id in connection_ids:
                conn = self.connections.get(conn_id)
                if conn and conn.get_status() == ConnectionStatusEnum.ACCEPTED:
                    connected_users.append(conn.get_other_user(user_id))
            return connected_users

    def get_pending_requests(self, user_id: str) -> List[Connection]:
        pending = []
        for conn in self.connections.values():
            if conn.get_receiver_id() == user_id and conn.get_status() == ConnectionStatusEnum.PENDING:
                pending.append(conn)
        return pending

    def are_connected(self, user1_id: str, user2_id: str) -> bool:
        conn = self._get_existing_connection(user1_id, user2_id)
        return conn is not None and conn.get_status() == ConnectionStatusEnum.ACCEPTED

class Content:
    def __init__(self, id: str, content: str, created_at: datetime, updated_at: datetime, author: User):
        self.id = id
        self.content = content
        self.created_at = created_at
        self.updated_at = updated_at
        self.author = author

    def get_id(self):
        return self.id

    def get_content(self):
        return self.content

    def get_created_at(self):
        return self.created_at

    def get_updated_at(self):
        return self.updated_at

    def get_author(self):
        return self.author

    def get_author_id(self):
        return self.author.id

    def get_author_name(self):
        return self.author.name

class LikeTypeEnum(Enum):
    LIKE = 1
    LOVE = 2
    LAUGH = 3
    CHEERS = 4
    DISLIKE = 5

class LikeContentMixin:
    def __init__(self):
        self.likes = {}
        self.likes_lock = threading.Lock()
        self.like_count = 0

    def like(self, userid: str, like_type: LikeTypeEnum):
        with self.likes_lock:
            if userid not in self.likes:
                self.like_count += 1
            self.likes[userid] = like_type
        return True

    def unlike(self, userid: str):
        with self.likes_lock:
            if userid in self.likes:
                del self.likes[userid]
                self.like_count -= 1
        return True

    def get_likes(self):
        with self.likes_lock:
            return self.likes

    def get_like_count(self):
        with self.likes_lock:
            return self.like_count

class CommentContentMixin:
    def __init__(self):
        self.comments = []
        self.comments_lock = threading.Lock()

    def comment(self, comment):
        with self.comments_lock:
            self.comments.append(comment)
        return True

    def get_comments(self):
        with self.comments_lock:
            return self.comments

class Comment(Content, LikeContentMixin):
    def __init__(self, id: str, content: str, created_at: datetime, updated_at: datetime, author, parent_post):
        super().__init__(id, content, created_at, updated_at, author)
        LikeContentMixin.__init__(self)
        self.parent_post = parent_post

    def get_parent_post(self):
        return self.parent_post

class Post(Content, LikeContentMixin, CommentContentMixin):
    def __init__(self, id: str, content: str, created_at: datetime, updated_at: datetime, author: User):
        super().__init__(id, content, created_at, updated_at, author)
        LikeContentMixin.__init__(self)
        CommentContentMixin.__init__(self)

class ContentManager:
    def __init__(self):
        self.posts = {}
        self.posts_lock = threading.Lock()
        self.comments = {}
        self.comments_lock = threading.Lock()

    def add_post(self, post: Post):
        with self.posts_lock:
            self.posts[post.get_id()] = post
        return True

    def get_post(self, post_id: str):
        return self.posts.get(post_id)

    def get_all_posts(self):
        return list(self.posts.values())

    def add_comment(self, comment: Comment):
        with self.comments_lock:
            self.comments[comment.get_id()] = comment
        return True

    def get_comment(self, comment_id: str):
        return self.comments.get(comment_id)

    def get_comments(self, post_id: str):
        post = self.get_post(post_id)
        if not post:
            return []
        return post.get_comments()

    def get_all_comments(self):
        return list(self.comments.values())

    def get_user_posts(self, user_id: str) -> List:
        return [post for post in self.posts.values() if post.get_author_id() == user_id]


class PostObserver(ABC):
    @abstractmethod
    def on_post_created(self, post, author_id: str, follower_ids: List[str]) -> None:
        pass


class FeedItem:
    """Wrapper for heap comparison - newer posts have higher priority"""
    def __init__(self, post):
        self.post = post
        self.timestamp = post.get_created_at().timestamp()

    def __lt__(self, other):
        return self.timestamp > other.timestamp

    def __eq__(self, other):
        return self.timestamp == other.timestamp


class FeedManager(PostObserver):
    def __init__(self, linkedin_service: LinkedinService):
        self.global_user_feed_limit = 100
        self.linkedin_service = linkedin_service
        self.user_feeds: Dict[str, List[FeedItem]] = {}
        self.feed_locks: Dict[str, threading.Lock] = {}
        self.global_lock = threading.Lock()

    def _get_user_lock(self, user_id: str) -> threading.Lock:
        with self.global_lock:
            if user_id not in self.feed_locks:
                self.feed_locks[user_id] = threading.Lock()
            return self.feed_locks[user_id]

    def _ensure_user_feed(self, user_id: str):
        with self.global_lock:
            if user_id not in self.user_feeds:
                self.user_feeds[user_id] = []

    def on_post_created(self, post, author_id: str, follower_ids: List[str]) -> None:
        """Fan-out on write: push post to all followers' feeds"""

        feed_item = FeedItem(post)

        all_recipients = set(follower_ids)
        all_recipients.add(author_id)

        for user_id in all_recipients:
            self._ensure_user_feed(user_id)
            lock = self._get_user_lock(user_id)

            with lock:
                heapq.heappush(self.user_feeds[user_id], feed_item)
                if len(self.user_feeds[user_id]) > self.global_user_feed_limit:
                    heapq.heappop(self.user_feeds[user_id])

    def get_feed(self, user_id: str) -> List:

        self._ensure_user_feed(user_id)
        lock = self._get_user_lock(user_id)

        with lock:
            feed_items = self.user_feeds[user_id]
            return [item.post for item in feed_items]

    def on_connection_accepted(self, user1_id: str, user2_id: str) -> None:
        """When users connect, backfill each other's recent posts into feeds"""

        user1_posts = self.linkedin_service.content_manager.get_user_posts(user1_id)
        user2_posts = self.linkedin_service.content_manager.get_user_posts(user2_id)

        for post in user2_posts:
            self._ensure_user_feed(user1_id)
            lock = self._get_user_lock(user1_id)
            with lock:
                heapq.heappush(self.user_feeds[user1_id], FeedItem(post))
                if len(self.user_feeds[user1_id]) > self.global_user_feed_limit:
                    heapq.heappop(self.user_feeds[user1_id])

        for post in user1_posts:
            self._ensure_user_feed(user2_id)
            lock = self._get_user_lock(user2_id)
            with lock:
                heapq.heappush(self.user_feeds[user2_id], FeedItem(post))
                if len(self.user_feeds[user2_id]) > self.global_user_feed_limit:
                    heapq.heappop(self.user_feeds[user2_id])

class NotificationStrategy(ABC):
    @abstractmethod
    def send(self, user, notification: Notification) -> bool:
        pass


class EmailNotificationStrategy(NotificationStrategy):
    def send(self, user, notification: Notification) -> bool:
        print(f"[EMAIL] To: {user.get_name()} | {notification.get_type().name}: {notification.get_message()}")
        return True


class PushNotificationStrategy(NotificationStrategy):
    def send(self, user, notification: Notification) -> bool:
        print(f"[PUSH] To: {user.get_name()} | {notification.get_type().name}: {notification.get_message()}")
        return True


class InAppNotificationStrategy(NotificationStrategy):
    def send(self, user, notification: Notification) -> bool:
        user.add_notification(notification)
        print(f"[IN-APP] To: {user.get_name()} | {notification.get_type().name}: {notification.get_message()}")
        return True


class NotificationSystem:
    _notification_counter = 0

    def __init__(self, linkedin_service):
        self.linkedin_service = linkedin_service
        self.strategies: List[NotificationStrategy] = []
        self.lock = threading.Lock()

    def add_strategy(self, strategy: NotificationStrategy):
        self.strategies.append(strategy)

    def remove_strategy(self, strategy: NotificationStrategy):
        self.strategies.remove(strategy)

    def _create_notification(self, notification_type: NotificationTypeEnum, message: str, from_user_id: str) -> Notification:
        NotificationSystem._notification_counter += 1
        return Notification(
            f"notif_{NotificationSystem._notification_counter}",
            notification_type,
            message,
            from_user_id
        )

    def notify(self, user_id: str, notification_type: NotificationTypeEnum, message: str, from_user_id: str) -> bool:
        user = self.linkedin_service.user_manager.get_user(user_id)
        if not user:
            return False

        notification = self._create_notification(notification_type, message, from_user_id)

        with self.lock:
            for strategy in self.strategies:
                strategy.send(user, notification)

        return True

    def notify_connection_request(self, sender_id: str, receiver_id: str):
        sender = self.linkedin_service.user_manager.get_user(sender_id)
        message = f"{sender.get_name()} sent you a connection request"
        self.notify(receiver_id, NotificationTypeEnum.CONNECTION_REQUEST, message, sender_id)

    def notify_connection_accepted(self, accepter_id: str, requester_id: str):
        accepter = self.linkedin_service.user_manager.get_user(accepter_id)
        message = f"{accepter.get_name()} accepted your connection request"
        self.notify(requester_id, NotificationTypeEnum.CONNECTION_ACCEPTED, message, accepter_id)

    def notify_post_liked(self, liker_id: str, post_author_id: str, post_id: str):
        if liker_id == post_author_id:
            return
        liker = self.linkedin_service.user_manager.get_user(liker_id)
        message = f"{liker.get_name()} liked your post"
        self.notify(post_author_id, NotificationTypeEnum.POST_LIKED, message, liker_id)

    def notify_post_commented(self, commenter_id: str, post_author_id: str, post_id: str):
        if commenter_id == post_author_id:
            return
        commenter = self.linkedin_service.user_manager.get_user(commenter_id)
        message = f"{commenter.get_name()} commented on your post"
        self.notify(post_author_id, NotificationTypeEnum.POST_COMMENTED, message, commenter_id)

    def notify_new_post(self, author_id: str, follower_ids: List[str], post_id: str):
        author = self.linkedin_service.user_manager.get_user(author_id)
        message = f"{author.get_name()} shared a new post"
        for follower_id in follower_ids:
            if follower_id != author_id:
                self.notify(follower_id, NotificationTypeEnum.NEW_POST, message, author_id)


class SearchStrategy(ABC):
    @abstractmethod
    def search(self, query: str) -> List:
        pass


class UserSearchStrategy(SearchStrategy):
    def __init__(self, linkedin_service):
        self.linkedin_service = linkedin_service

    def search(self, query: str) -> List:
        query_lower = query.lower()
        results = []
        for user in self.linkedin_service.user_manager.get_all_users():
            if query_lower in user.name.lower():
                results.append(user)
            elif user.profile.get_title() and query_lower in user.profile.get_title().lower():
                results.append(user)
        return results


class PostSearchStrategy(SearchStrategy):
    def __init__(self, linkedin_service):
        self.linkedin_service = linkedin_service

    def search(self, query: str) -> List:
        query_lower = query.lower()
        results = []
        for post in self.linkedin_service.content_manager.get_all_posts():
            if query_lower in post.get_content().lower():
                results.append(post)
        return results


class SearchSystem:
    def __init__(self):
        self.strategies: Dict[str, SearchStrategy] = {}

    def add_strategy(self, name: str, strategy: SearchStrategy):
        self.strategies[name] = strategy

    def search_users(self, query: str) -> List:
        if "user" in self.strategies:
            return self.strategies["user"].search(query)
        return []

    def search_posts(self, query: str) -> List:
        if "post" in self.strategies:
            return self.strategies["post"].search(query)
        return []

    def search_all(self, query: str) -> Dict[str, List]:
        results = {}
        for name, strategy in self.strategies.items():
            results[name] = strategy.search(query)
        return results


class LinkedinService:
    def __init__(self):
        self.user_manager = UserManager()
        self.connection_manager = ConnectionManager()
        self.content_manager = ContentManager()
        self.feed_manager = FeedManager(self)
        self.notification_system = NotificationSystem(self)
        self.search_system = SearchSystem()

        self.notification_system.add_strategy(InAppNotificationStrategy())
        self.search_system.add_strategy("user", UserSearchStrategy(self))
        self.search_system.add_strategy("post", PostSearchStrategy(self))

        self._post_counter = 0
        self._comment_counter = 0

    def create_user(self, name: str) -> str:
        return self.user_manager.create_user(name)

    def get_user(self, user_id: str):
        return self.user_manager.get_user(user_id)

    def update_profile(self, user_id: str, profile) -> bool:
        return self.user_manager.update_user(user_id, profile)

    def send_connection_request(self, sender_id: str, receiver_id: str) -> Optional[Connection]:
        connection = self.connection_manager.send_connection_request(sender_id, receiver_id)
        if connection:
            self.notification_system.notify_connection_request(sender_id, receiver_id)
        return connection

    def accept_connection(self, connection_id: str, user_id: str) -> bool:
        connection = self.connection_manager.get_connection(connection_id)
        if not connection:
            return False

        result = self.connection_manager.accept_connection(connection_id, user_id)
        if result:
            self.notification_system.notify_connection_accepted(user_id, connection.get_sender_id())
            self.feed_manager.on_connection_accepted(
                connection.get_sender_id(),
                connection.get_receiver_id()
            )
        return result

    def reject_connection(self, connection_id: str, user_id: str) -> bool:
        return self.connection_manager.reject_connection(connection_id, user_id)

    def get_connections(self, user_id: str) -> List[str]:
        return self.connection_manager.get_user_connections(user_id)

    def get_pending_requests(self, user_id: str) -> List[Connection]:
        return self.connection_manager.get_pending_requests(user_id)

    def create_post(self, user_id: str, content: str) -> Optional[Post]:
        user = self.user_manager.get_user(user_id)
        if not user:
            return None

        self._post_counter += 1
        post = Post(
            f"post_{self._post_counter}",
            content,
            datetime.now(),
            datetime.now(),
            user
        )
        self.content_manager.add_post(post)

        connections = self.connection_manager.get_user_connections(user_id)

        self.feed_manager.on_post_created(post, user_id, connections)

        self.notification_system.notify_new_post(user_id, connections, post.get_id())

        return post

    def get_post(self, post_id: str) -> Optional[Post]:
        return self.content_manager.get_post(post_id)

    def like_post(self, user_id: str, post_id: str, like_type: LikeTypeEnum = LikeTypeEnum.LIKE) -> bool:
        post = self.content_manager.get_post(post_id)
        if not post:
            return False

        post.like(user_id, like_type)
        self.notification_system.notify_post_liked(user_id, post.get_author_id(), post_id)
        return True

    def unlike_post(self, user_id: str, post_id: str) -> bool:
        post = self.content_manager.get_post(post_id)
        if not post:
            return False

        post.unlike(user_id)
        return True

    def comment_on_post(self, user_id: str, post_id: str, content: str) -> Optional[Comment]:
        user = self.user_manager.get_user(user_id)
        post = self.content_manager.get_post(post_id)
        if not user or not post:
            return None

        self._comment_counter += 1
        comment = Comment(
            f"comment_{self._comment_counter}",
            content,
            datetime.now(),
            datetime.now(),
            user,
            post
        )
        post.comment(comment)
        self.content_manager.add_comment(comment)
        self.notification_system.notify_post_commented(user_id, post.get_author_id(), post_id)
        return comment

    def get_feed(self, user_id: str, limit: int = 20) -> List[Post]:
        return self.feed_manager.get_feed(user_id, limit)

    def search_users(self, query: str) -> List:
        return self.search_system.search_users(query)

    def search_posts(self, query: str) -> List:
        return self.search_system.search_posts(query)


if __name__ == "__main__":
    linkedin = LinkedinService()

    print("=== Creating Users ===")
    alice_id = linkedin.create_user("Alice Johnson")
    bob_id = linkedin.create_user("Bob Smith")
    charlie_id = linkedin.create_user("Charlie Brown")

    print(f"Created users: Alice ({alice_id}), Bob ({bob_id}), Charlie ({charlie_id})")

    alice = linkedin.get_user(alice_id)
    alice.get_profile().set_title("Software Engineer at Google")
    alice.get_profile().set_summary("Passionate about building scalable systems")

    print("\n=== Connection Requests ===")
    conn1 = linkedin.send_connection_request(alice_id, bob_id)
    conn2 = linkedin.send_connection_request(alice_id, charlie_id)

    print("\n=== Accepting Connections ===")
    linkedin.accept_connection(conn1.get_id(), bob_id)
    linkedin.accept_connection(conn2.get_id(), charlie_id)

    print(f"\nAlice's connections: {linkedin.get_connections(alice_id)}")

    print("\n=== Creating Posts ===")
    post1 = linkedin.create_post(alice_id, "Excited to share that I just got promoted! #career #growth")
    post2 = linkedin.create_post(bob_id, "Great article on system design: https://example.com")

    print("\n=== Interactions ===")
    linkedin.like_post(bob_id, post1.get_id(), LikeTypeEnum.CHEERS)
    linkedin.like_post(charlie_id, post1.get_id(), LikeTypeEnum.LOVE)
    linkedin.comment_on_post(bob_id, post1.get_id(), "Congratulations Alice! Well deserved!")

    print(f"\nPost likes: {post1.get_like_count()}")
    print(f"Post comments: {len(post1.get_comments())}")

    print("\n=== Feed ===")
    print(f"Bob's feed:")
    for post in linkedin.get_feed(bob_id):
        print(f"  - {post.get_author_name()}: {post.get_content()[:50]}...")

    print("\n=== Search ===")
    print(f"Search for 'Alice': {[u.get_name() for u in linkedin.search_users('Alice')]}")
    print(f"Search posts for 'promoted': {[p.get_content()[:30] for p in linkedin.search_posts('promoted')]}")

    print("\n=== Alice's Notifications ===")
    for notif in alice.get_notifications():
        print(f"  - [{notif.get_type().name}] {notif.get_message()}")