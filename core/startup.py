"""
core/startup.py

Application startup manager.

Responsibilities:
- Initialize configuration
- Initialize logging
- Create the Assistant
- Handle startup and shutdown
"""

from __future__ import annotations

from config import config
from core.assistant import Assistant
from core.logger import LoggerManager


class StartupManager:
    """
    Responsible for bootstrapping Suchi OS.
    """

    def __init__(self) -> None:
        self.logger = LoggerManager.get_logger(self.__class__.__name__)
        self.assistant: Assistant | None = None

    def initialize(self) -> Assistant:
        """
        Initialize the application.
        """

        # Ensure required folders exist
        config.create_directories()

        self.logger.info("Initializing Suchi OS...")
        self.logger.info("Loading configuration...")

        self.assistant = Assistant()

        self.logger.info("Initialization completed.")

        return self.assistant

    def shutdown(self) -> None:
        """
        Shutdown the application gracefully.
        """

        if self.assistant is not None:
            self.assistant.stop()

        self.logger.info("Suchi OS has been shut down.")
