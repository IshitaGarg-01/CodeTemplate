"""
Logging Framework
=================

Primary Requirements:
- Support DEBUG, INFO, WARNING, and ERROR levels.
- Route logs to one or more appenders.
- Ignore messages below a configured minimum level.
- Keep the logger implementation small and extensible.

Entities:
- LogLevel
- LogMessage
- LogAppender
- ConsoleAppender
- FileAppender
- Logger
"""

from enum import Enum
from datetime import datetime
from abc import ABC, abstractmethod


class LogLevel(Enum):
    DEBUG = 10
    INFO = 20
    WARNING = 30
    ERROR = 40


class LogMessage:
    def __init__(self, level: LogLevel, message: str):
        self.level = level
        self.message = message
        self.timestamp = datetime.now()


class LogAppender(ABC):
    @abstractmethod
    def append(self, log_message: LogMessage):
        pass


class ConsoleAppender(LogAppender):
    def append(self, log_message: LogMessage):
        print(
            f"{log_message.timestamp.isoformat()} "
            f"[{log_message.level.name}] {log_message.message}"
        )


class FileAppender(LogAppender):
    def __init__(self, file_path: str):
        self.file_path = file_path

    def append(self, log_message: LogMessage):
        with open(self.file_path, "a", encoding="utf-8") as file:
            file.write(
                f"{log_message.timestamp.isoformat()} "
                f"[{log_message.level.name}] {log_message.message}\n"
            )


class Logger:
    def __init__(self, minimum_level: LogLevel = LogLevel.INFO):
        self.minimum_level = minimum_level
        self.appenders = []

    def add_appender(self, appender: LogAppender):
        self.appenders.append(appender)

    def set_minimum_level(self, level: LogLevel):
        self.minimum_level = level

    def log(self, level: LogLevel, message: str):
        if level.value < self.minimum_level.value:
            return

        log_message = LogMessage(level, message)
        for appender in self.appenders:
            appender.append(log_message)

    def debug(self, message: str):
        self.log(LogLevel.DEBUG, message)

    def info(self, message: str):
        self.log(LogLevel.INFO, message)

    def warning(self, message: str):
        self.log(LogLevel.WARNING, message)

    def error(self, message: str):
        self.log(LogLevel.ERROR, message)


if __name__ == "__main__":
    logger = Logger(LogLevel.DEBUG)
    logger.add_appender(ConsoleAppender())
    logger.info("Application started")
    logger.error("Database unavailable")
