"""
core/logger.py

Central logging system for Suchi OS.

Responsibilities:
- Configure console logging
- Configure file logging
- Create reusable loggers
"""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler

from config import config


class LoggerManager:
    """
    Creates and manages application loggers.
    """

    _configured = False

    @classmethod
    def configure(cls) -> None:
        """
        Configure the root logger.
        """

        if cls._configured:
            return

        config.create_directories()

        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        file_handler = RotatingFileHandler(
            filename=config.log_file,
            maxBytes=5 * 1024 * 1024,
            backupCount=5,
            encoding="utf-8",
        )
        file_handler.setFormatter(formatter)

        root_logger = logging.getLogger()

        root_logger.setLevel(logging.INFO)

        root_logger.addHandler(console_handler)
        root_logger.addHandler(file_handler)

        cls._configured = True

    @staticmethod
    def get_logger(name: str) -> logging.Logger:
        """
        Return a configured logger.
        """
        LoggerManager.configure()
        return logging.getLogger(name)
