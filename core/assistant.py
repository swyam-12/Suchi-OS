"""
core/assistant.py

Central Assistant Kernel for Suchi OS.

Responsibilities:
- Manage application lifecycle
- Coordinate future modules
- Provide startup and shutdown hooks
"""

from __future__ import annotations

from core.logger import LoggerManager


class Assistant:
    """
    Main Assistant Kernel.

    This class is the heart of Suchi OS.
    Future modules like AI, Speech, Memory,
    Vision and Plugins will be attached here.
    """

    def __init__(self) -> None:
        self.logger = LoggerManager.get_logger(self.__class__.__name__)
        self._running = False

    @property
    def is_running(self) -> bool:
        """
        Returns whether the assistant is running.
        """
        return self._running

    def start(self) -> None:
        """
        Start the assistant.
        """

        if self._running:
            self.logger.warning("Assistant is already running.")
            return

        self.logger.info("=" * 60)
        self.logger.info("Starting Suchi OS...")
        self.logger.info("Initializing Assistant Kernel...")

        self._running = True

        self.logger.info("Assistant started successfully.")
        self.logger.info("=" * 60)

    def stop(self) -> None:
        """
        Stop the assistant.
        """

        if not self._running:
            self.logger.warning("Assistant is already stopped.")
            return

        self.logger.info("Stopping Suchi OS...")

        self._running = False

        self.logger.info("Shutdown complete.")
