"""

StackOverFlow is a website where people can post thier question, and other users can answer that and interact in comments.

Primary Requirements:
- User can post question, answer, and comment to both question and answer.
- User can upvote or downvote a question or answer.
- User can accept an answer as the best answer.
- Users can have a reputation score based on the number of upvotes and downvotes they have received. (depends on type)
- Questions can have tags.
- Should be able to filter based on keywords, tags, and Users.

Scope:
- Concurrent operations handling.
- Consistency of data.
- Scalability.

Class Design:

User
- Id
- Name
- reputation_score
- lock (for reputation score changes)
- serScore(int)

Post (abstract class)
- Id
- Content
- CreatedAt
- UpdatedAt
- Author (User)

VoteTypeEnum(Enum):
- UPVOTE
- DOWNVOTE

VotablePost(Post, ABC)
- VoteCount (int)
- Votes (dict[User, VoteTypeEnum])
- vote(user: User, vote_type: VoteTypeEnum) -> bool

CommentablePost(Post, ABC)
- Comments (List[Comment])
- add_comment(comment: Comment) -> bool

TitledPost(Post, ABC)
- Title
- get_title(self) -> str
- set_title(self, title: str) -> None

Question(VotablePost, CommentablePost)
- Tags (List[Tag])
- Answers (List[Answer])
- AcceptedAnswer (Answer)

Answer(VotablePost, CommentablePost)
- Question (Question)
- IsAccepted (bool)
- Set_as_accepted()
- Unset_as_accepted()

Comment(Post)
- ParentPost (Post)

Tag
- Name

StackOverflowService
- users (dict[UserId, User])
- tags (dict[TagId, Tag])
- questions (dict[QuestionId, Question])
- answers (dict[AnswerId, Answer])
- comments (dict[CommentId, Comment])
- CreateUser(user: User) -> bool
- CreateTag(tag: Tag) -> bool
- CreateQuestion(user_id, title: str, body: str, tags: List[Tag]) -> bool
- CreateAnswer(user_id, question_id, body: str) -> bool
- CreateComment(user_id, post: Post, body: str) -> bool
- Vote(user: User, post: Post, vote_type: VoteTypeEnum) -> bool
- search(SearchStrategies: List[SearchStrategy]) -> List[Post]

PostEventTypeEnum(Enum):
- QuestionUpVoke
- QuestionDownVoke
- AnswerUpVoke
- AnswerDownVoke
- AcceptedAnswer

PostEvent:
- Post
- actor
- EventType

ReputationManager(PostObserver)
- on_event(event: PostEvent) -> bool

SearchStrategy(ABC):
- search(StackOverflowService: StackOverflowService) -> List[Post]

KeywordSearchStrategy(SearchStrategy):
- search(StackOverflowService: StackOverflowService) -> List[Post]

TagSearchStrategy(SearchStrategy):
- search(StackOverflowService: StackOverflowService) -> List[Post]

UserSearchStrategy(SearchStrategy):
- search(StackOverflowService: StackOverflowService) -> List[Post]

"""

from enum import Enum
import threading
from datetime import datetime
from abc import ABC, abstractmethod
from typing import List, Dict, Optional

class VoteTypeEnum(Enum):
    UPVOTE = 1
    DOWNVOTE = 2

class PostEventTypeEnum(Enum):
    ACCEPTED_ANSWER = 1
    QUESTION_UPVOTE = 2
    QUESTION_DOWNVOTE = 3
    ANSWER_UPVOTE = 4
    ANSWER_DOWNVOTE = 5


class PostEvent:
    def __init__(self, post, actor, event_type: PostEventTypeEnum):
        self.post = post
        self.actor = actor
        self.event_type = event_type

    def get_post(self):
        return self.post

    def get_actor(self):
        return self.actor

    def get_event_type(self):
        return self.event_type

    def get_post_author(self):
        return self.post.get_author()


class PostObserver(ABC):
    @abstractmethod
    def on_event(self, event: PostEvent):
        pass


class ReputationManager(PostObserver):
    REPUTATION_SCORES = {
        PostEventTypeEnum.QUESTION_UPVOTE: 5,
        PostEventTypeEnum.QUESTION_DOWNVOTE: -2,
        PostEventTypeEnum.ANSWER_UPVOTE: 10,
        PostEventTypeEnum.ANSWER_DOWNVOTE: -2,
        PostEventTypeEnum.ACCEPTED_ANSWER: 15,
    }

    def on_event(self, event: PostEvent):
        event_type = event.get_event_type()
        post_author = event.get_post_author()

        if event_type not in self.REPUTATION_SCORES:
            return False

        score_change = self.REPUTATION_SCORES[event_type]
        post_author.serScore(score_change)

        print(f"[Reputation] {post_author.name}: {event_type.name} -> {score_change:+d} (total: {post_author.reputation_score})")
        return True

class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.reputation_score = 0
        self.lock = threading.Lock()

    def get_reputation_score(self):
        with self.lock:
            return self.reputation_score

    def serScore(self, score_change: int):
        with self.lock:
            self.reputation_score += score_change
            return True

class Post:
    def __init__(self, id, content, created_at, updated_at, author: User):
        self.id = id
        self.content = content
        self.created_at = created_at
        self.updated_at = updated_at
        self.author = author
        self.author_lock = threading.Lock()

    def get_id(self):
        return self.id

    def get_content(self):
        return self.content

    def get_created_at(self):
        return self.created_at

    def get_updated_at(self):
        return self.updated_at

    def get_author(self):
        with self.author_lock:
            return self.author

    def set_author(self, author: User):
        with self.author_lock:
            self.author = author

    def get_author_id(self):
        with self.author_lock:
            return self.author.id

    def get_author_name(self):
        with self.author_lock:
            return self.author.name

class TitledPostMixin:
    def __init__(self, title):
        self.title = title
        self.title_lock = threading.Lock()

    def get_title(self):
        with self.title_lock:
            return self.title

    def set_title(self, title: str):
        with self.title_lock:
            self.title = title

class VotablePostMixin:
    def __init__(self, reputation_monitor: PostObserver):
        self.vote_count = 0
        self.votes = {}
        self.vote_lock = threading.Lock()
        self.reputation_monitor = reputation_monitor

    def get_vote_count(self):
        with self.vote_lock:
            return self.vote_count

    def get_votes(self):
        with self.vote_lock:
            return list(self.votes.values())

    def get_vote_type(self, user: User):
        with self.vote_lock:
            return self.votes.get(user)

    def vote(self, user: User, vote_type: VoteTypeEnum):
        with self.vote_lock:
            if user in self.votes and self.votes[user] == vote_type:
                return False

            old_vote = self.votes.get(user)

            if old_vote is not None:
                if old_vote == VoteTypeEnum.UPVOTE:
                    self.vote_count -= 1
                elif old_vote == VoteTypeEnum.DOWNVOTE:
                    self.vote_count += 1

            if vote_type == VoteTypeEnum.UPVOTE:
                self.vote_count += 1
            elif vote_type == VoteTypeEnum.DOWNVOTE:
                self.vote_count -= 1

            self.votes[user] = vote_type
            self.updated_at = datetime.now()

            post_type = "question" if isinstance(self, Question) else "answer"

            event_type = None
            if post_type == "question":
                event_type = PostEventTypeEnum.QUESTION_UPVOTE if vote_type == VoteTypeEnum.UPVOTE else PostEventTypeEnum.QUESTION_DOWNVOTE
            elif post_type == "answer":
                event_type = PostEventTypeEnum.ANSWER_UPVOTE if vote_type == VoteTypeEnum.UPVOTE else PostEventTypeEnum.ANSWER_DOWNVOTE

            self.reputation_monitor.on_event(PostEvent(self, user, event_type))
            return True

class CommentablePostMixin:
    def __init__(self):
        self.comments = []
        self.comments_lock = threading.Lock()

    def get_comments(self):
        with self.comments_lock:
            return self.comments

    def add_comment(self, comment):
        with self.comments_lock:
            self.comments.append(comment)
        return True

class Question(Post, TitledPostMixin, VotablePostMixin, CommentablePostMixin):
    def __init__(self, id, title, content, created_at, updated_at, author: User, tags, reputation_monitor: PostObserver):
        super().__init__(id, content, created_at, updated_at, author)
        TitledPostMixin.__init__(self, title)
        VotablePostMixin.__init__(self, reputation_monitor)
        CommentablePostMixin.__init__(self)
        self.tags = tags
        self.tags_lock = threading.Lock()
        self.answers = []
        self.answers_lock = threading.Lock()
        self.accepted_answer = None
        self.accepted_answer_lock = threading.Lock()

    def get_tags(self):
        with self.tags_lock:
            return self.tags

    def add_tag(self, tag):
        with self.tags_lock:
            self.tags.append(tag)
        return True

    def get_answers(self):
        with self.answers_lock:
            return self.answers

    def add_answer(self, answer):
        with self.answers_lock:
            self.answers.append(answer)
        return True

    def get_accepted_answer(self):
        with self.accepted_answer_lock:
            return self.accepted_answer

    def set_accepted_answer(self, answer):
        if self.accepted_answer:
            self.accepted_answer.is_accepted = False
        with self.accepted_answer_lock:
            self.accepted_answer = answer
        answer.set_as_accepted()
        self.reputation_monitor.on_event(PostEvent(answer, answer.get_author(), PostEventTypeEnum.ACCEPTED_ANSWER))
        return True

class Answer(Post, VotablePostMixin, CommentablePostMixin):
    def __init__(self, id, content, created_at, updated_at, author: User, question, reputation_monitor: PostObserver):
        super().__init__(id, content, created_at, updated_at, author)
        VotablePostMixin.__init__(self, reputation_monitor)
        CommentablePostMixin.__init__(self)
        self.question = question
        self.is_accepted = False
        self.is_accepted_lock = threading.Lock()

    def get_question(self):
        return self.question

    def set_as_accepted(self):
        with self.is_accepted_lock:
            self.is_accepted = True
        return True

    def unset_as_accepted(self):
        with self.is_accepted_lock:
            self.is_accepted = False
        return True

class Comment(Post):
    def __init__(self, id, content, created_at, updated_at, author: User, parent_post):
        super().__init__(id, content, created_at, updated_at, author)
        self.parent_post = parent_post

    def get_parent_post(self):
        return self.parent_post

    def get_title(self):
        return None

class Tag:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def get_name(self):
        return self.name

class SearchCategoriesEnum(Enum):
    KEYWORD = 1
    TAG = 2
    USER = 3

class StackOverflowService:
    def __init__(self):
        self.users = {}
        self.tags = {}
        self.questions = {}
        self.answers = {}
        self.comments = {}
        self.reputation_manager = ReputationManager()

    def get_user(self, user_id: str):
        return self.users.get(user_id)

    def create_user(self, user_name: str):
        user = User(f"user_{len(self.users) + 1}", user_name)
        self.users[user.id] = user
        return user

    def get_tag(self, tag_id: str):
        return self.tags.get(tag_id)

    def create_tag(self, tag_name: str):
        tag = Tag(f"tag_{len(self.tags) + 1}", tag_name)
        self.tags[tag.id] = tag
        return tag

    def get_question(self, question_id: str):
        return self.questions.get(question_id)

    def create_question(self, user_id: str, title: str, body: str, tags: List):
        user = self.users.get(user_id)
        if not user:
            raise ValueError(f"User {user_id} not found")
        question = Question(
            f"question_{len(self.questions) + 1}",
            title, body, datetime.now(), datetime.now(),
            user, tags, self.reputation_manager
        )
        self.questions[question.id] = question
        return question

    def get_answer(self, answer_id: str):
        return self.answers.get(answer_id)

    def create_answer(self, user_id: str, question_id: str, body: str):
        user = self.users.get(user_id)
        if not user:
            raise ValueError(f"User {user_id} not found")
        question = self.questions.get(question_id)
        if not question:
            raise ValueError(f"Question {question_id} not found")
        answer = Answer(
            f"answer_{len(self.answers) + 1}",
            body, datetime.now(), datetime.now(),
            user, question, self.reputation_manager
        )
        self.answers[answer.id] = answer
        question.add_answer(answer)
        return answer

    def create_comment(self, user_id: str, post_id: str, body: str):
        user = self.users.get(user_id)
        if not user:
            raise ValueError(f"User {user_id} not found")
        post = self.questions.get(post_id) or self.answers.get(post_id)
        if not post:
            raise ValueError(f"Post {post_id} not found")
        comment = Comment(
            f"comment_{len(self.comments) + 1}",
            body, datetime.now(), datetime.now(),
            user, post
        )
        self.comments[comment.id] = comment
        post.add_comment(comment)
        return comment

    def vote(self, user_id: str, post_id: str, vote_type: VoteTypeEnum):
        user = self.users.get(user_id)
        if not user:
            raise ValueError(f"User {user_id} not found")
        post = self.questions.get(post_id) or self.answers.get(post_id)
        if not post:
            raise ValueError(f"Post {post_id} not found")
        return post.vote(user, vote_type)

    def accept_answer(self, user_id: str, question_id: str, answer_id: str):
        user = self.users.get(user_id)
        if not user:
            raise ValueError(f"User {user_id} not found")
        question = self.questions.get(question_id)
        if not question:
            raise ValueError(f"Question {question_id} not found")
        if question.get_author_id() != user_id:
            raise ValueError("Only question author can accept an answer")
        answer = self.answers.get(answer_id)
        if not answer:
            raise ValueError(f"Answer {answer_id} not found")
        return question.set_accepted_answer(answer)

    def get_all_posts(self):
        return list(self.questions.values()) + list(self.answers.values()) + list(self.comments.values())

    def search(self, strategies: List):
        results = []
        for strategy in strategies:
            results.extend(strategy.search())
        return list(set(results))

class SearchStrategy(ABC):
    @abstractmethod
    def search(self) -> List:
        pass

class KeywordSearchStrategy(SearchStrategy):
    def __init__(self, keywords: List[str], stackoverflow_service: StackOverflowService):
        self.stackoverflow_service = stackoverflow_service
        self.keywords = keywords

    def search(self) -> List:
        results = []
        all_posts = self.stackoverflow_service.get_all_posts()
        for post in all_posts:
            content = post.get_content() or ""
            title = post.get_title() if hasattr(post, 'get_title') and post.get_title() else ""
            searchable_text = (content + " " + title).lower()
            if any(keyword.lower() in searchable_text for keyword in self.keywords):
                results.append(post)
        return results

class TagSearchStrategy(SearchStrategy):
    def __init__(self, tags: List, stackoverflow_service: StackOverflowService):
        self.tags = tags
        self.stackoverflow_service = stackoverflow_service

    def search(self) -> List:
        results = []
        for question in self.stackoverflow_service.questions.values():
            question_tags = question.get_tags()
            if any(tag in question_tags for tag in self.tags):
                results.append(question)
        return results

class UserSearchStrategy(SearchStrategy):
    def __init__(self, user_id: str, stackoverflow_service: StackOverflowService):
        self.user_id = user_id
        self.stackoverflow_service = stackoverflow_service

    def search(self) -> List:
        results = []
        all_posts = self.stackoverflow_service.get_all_posts()
        for post in all_posts:
            if post.get_author_id() == self.user_id:
                results.append(post)
        return results

if __name__ == "__main__":
    service = StackOverflowService()

    alice = service.create_user("Alice")
    bob = service.create_user("Bob")
    charlie = service.create_user("Charlie")

    python_tag = service.create_tag("python")
    java_tag = service.create_tag("java")

    question = service.create_question(
        alice.id,
        "How to reverse a list in Python?",
        "I want to reverse a list without using built-in functions.",
        [python_tag]
    )

    answer = service.create_answer(
        bob.id,
        question.id,
        "You can use slicing: my_list[::-1]"
    )

    service.create_comment(charlie.id, question.id, "Good question!")

    print("\n--- Voting ---")
    service.vote(bob.id, question.id, VoteTypeEnum.UPVOTE)
    service.vote(charlie.id, question.id, VoteTypeEnum.UPVOTE)
    service.vote(alice.id, answer.id, VoteTypeEnum.UPVOTE)

    print("\n--- Accepting Answer ---")
    service.accept_answer(alice.id, question.id, answer.id)

    print("\n--- Final Reputation Scores ---")
    print(f"Alice: {alice.get_reputation_score()}")
    print(f"Bob: {bob.get_reputation_score()}")
    print(f"Charlie: {charlie.get_reputation_score()}")