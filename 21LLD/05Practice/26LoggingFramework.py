"""
Logging Framework
=================

Primary Requirements:
- Support DEBUG, INFO, WARNING, and ERROR levels.
- Route logs to one or more appenders.
- Ignore messages below a configured minimum level.
- Keep the logger implementation small and extensible.

Production enhancements:
- Thread-safe appenders
- LogFormatter
- Exception support
- Async queue
- Graceful shutdown
- Context fields
"""

from abc import ABC, abstractmethod
from collections import deque
from datetime import datetime
from enum import Enum
from threading import Condition, Lock, Thread
from typing import Dict, Optional
import os
import threading
import traceback


class LogLevel(Enum):
    DEBUG = 10
    INFO = 20
    WARNING = 30
    ERROR = 40


class ThreadContext:
    """Stores context values for the current thread."""

    _context = threading.local()

    @classmethod
    def set(cls, key: str, value: object):
        context = getattr(cls._context, "values", {})
        context[key] = value
        cls._context.values = context

    @classmethod
    def get(cls) -> Dict[str, object]:
        return dict(getattr(cls._context, "values", {}))

    @classmethod
    def clear(cls):
        cls._context.values = {}


class LogMessage:
    def __init__(
        self,
        level: LogLevel,
        message: str,
        context: Optional[Dict[str, object]] = None,
        exception: Optional[BaseException] = None,
    ):
        self.level = level
        self.message = message
        self.context = context or {}
        self.exception = exception
        self.timestamp = datetime.now()


class LogFormatter(ABC):
    @abstractmethod
    def format(self, log_message: LogMessage) -> str:
        pass


class TextFormatter(LogFormatter):
    def format(self, log_message: LogMessage) -> str:
        text = (
            f"{log_message.timestamp.isoformat()} "
            f"[{log_message.level.name}] {log_message.message}"
        )

        if log_message.context:
            text += f" context={log_message.context}"

        if log_message.exception:
            text += "\n" + "".join(
                traceback.format_exception(
                    type(log_message.exception),
                    log_message.exception,
                    log_message.exception.__traceback__,
                )
            )

        return text


class LogAppender(ABC):
    def __init__(
        self,
        formatter: LogFormatter = None,
        minimum_level: LogLevel = LogLevel.DEBUG,
    ):
        self.formatter = formatter or TextFormatter()
        self.minimum_level = minimum_level

    def should_append(self, log_message: LogMessage) -> bool:
        return log_message.level.value >= self.minimum_level.value

    @abstractmethod
    def append(self, log_message: LogMessage):
        pass


class ConsoleAppender(LogAppender):
    def __init__(
        self,
        formatter: LogFormatter = None,
        minimum_level: LogLevel = LogLevel.DEBUG,
    ):
        super().__init__(formatter, minimum_level)
        self.lock = Lock()

    def append(self, log_message: LogMessage):
        if not self.should_append(log_message):
            return

        with self.lock:
            print(self.formatter.format(log_message))


class FileAppender(LogAppender):
    def __init__(
        self,
        file_path: str,
        formatter: LogFormatter = None,
        minimum_level: LogLevel = LogLevel.DEBUG,
    ):
        super().__init__(formatter, minimum_level)
        self.file_path = file_path
        self.lock = Lock()
        os.makedirs(os.path.dirname(os.path.abspath(file_path)), exist_ok=True)

    def append(self, log_message: LogMessage):
        if not self.should_append(log_message):
            return

        with self.lock:
            with open(self.file_path, "a", encoding="utf-8") as file:
                file.write(self.formatter.format(log_message) + "\n")


class AsyncLogQueue:
    def __init__(self, appenders: list):
        self.appenders = appenders
        self.queue = deque()
        self.condition = threading.Condition()
        self.running = True
        self.pending = 0
        # Thread automatically invokes _run() when worker.start() is called.
        # _run() continuously waits for queued LogMessage objects and processes them.
        self.worker = Thread(target=self._run, daemon=True)
        self.worker.start().  # important to start the worker thread after initialization

    def enqueue(self, log_message: LogMessage):
        with self.condition:
            self.queue.append(log_message)
            self.pending += 1
            self.condition.notify()

    def _run(self):
        while True:
            with self.condition:
                while not self.queue and self.running:
                    self.condition.wait()

                if not self.queue:
                    if not self.running:
                        return
                    continue

                log_message = self.queue.popleft()

            for appender in self.appenders:
                appender.append(log_message)

            with self.condition:
                self.pending -= 1
                self.condition.notify_all()

    def flush(self):
        with self.condition:
            while self.pending:
                self.condition.wait(timeout=0.05)

    def shutdown(self):
        self.flush()
        with self.condition:
            self.running = False
            self.condition.notify_all()
        self.worker.join(timeout=2)


class Logger:
    def __init__(
        self,
        minimum_level: LogLevel = LogLevel.INFO,
        appenders: list = None,
        async_logging: bool = False,
    ):
        self.minimum_level = minimum_level
        self.appenders = appenders or []
        self.async_queue = AsyncLogQueue(self.appenders) if async_logging else None

    def add_appender(self, appender: LogAppender):
        self.appenders.append(appender)
        if self.async_queue:
            self.async_queue.appenders = self.appenders

    def set_minimum_level(self, level: LogLevel):
        self.minimum_level = level

    def log(
        self,
        level: LogLevel,
        message: str,
        context: Optional[Dict[str, object]] = None,
        exception: Optional[BaseException] = None,
    ):
        if level.value < self.minimum_level.value:
            return

        merged_context = {**ThreadContext.get(), **(context or {})}
        log_message = LogMessage(level, message, merged_context, exception)

        if self.async_queue:
            self.async_queue.enqueue(log_message)
            return

        for appender in self.appenders:
            appender.append(log_message)

    def debug(self, message: str, context=None, exception=None):
        self.log(LogLevel.DEBUG, message, context, exception)

    def info(self, message: str, context=None, exception=None):
        self.log(LogLevel.INFO, message, context, exception)

    def warning(self, message: str, context=None, exception=None):
        self.log(LogLevel.WARNING, message, context, exception)

    def error(self, message: str, context=None, exception=None):
        self.log(LogLevel.ERROR, message, context, exception)

    def flush(self):
        if self.async_queue:
            self.async_queue.flush()

    def shutdown(self):
        if self.async_queue:
            self.async_queue.shutdown()


if __name__ == "__main__":
    logger = Logger(LogLevel.DEBUG, async_logging=True)
    logger.add_appender(ConsoleAppender())

    ThreadContext.set("request_id", "REQ-123")
    logger.info("Application started", context={"service": "api"})

    try:
        raise RuntimeError("Database unavailable")
    except RuntimeError as error:
        logger.error("Request failed", exception=error)

    logger.shutdown()
