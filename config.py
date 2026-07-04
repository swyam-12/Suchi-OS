"""
config.py

Central configuration module for Suchi OS.

Responsibilities:
- Store application metadata
- Manage project paths
- Create required directories
- Expose global configuration values
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(slots=True)
class AppConfig:
    """
    Global configuration for Suchi OS.
    """

    # -------------------------------------------------
    # Application Information
    # -------------------------------------------------

    APP_NAME: str = "Suchi OS"
    VERSION: str = "0.1.0"
    AUTHOR: str = "Swyam Kumar"

    # -------------------------------------------------
    # Project Paths
    # -------------------------------------------------

    ROOT_DIR: Path = field(default_factory=lambda: Path(__file__).resolve().parent)
    LOGS_DIR: Path = field(init=False)
    DATABASE_DIR: Path = field(init=False)
    ASSETS_DIR: Path = field(init=False)
    PLUGINS_DIR: Path = field(init=False)
    TESTS_DIR: Path = field(init=False)
    DOCS_DIR: Path = field(init=False)

    # -------------------------------------------------
    # Logging
    # -------------------------------------------------

    LOG_FILE_NAME: str = "suchi.log"

    def __post_init__(self) -> None:
        """Initialize derived paths."""

        self.LOGS_DIR = self.ROOT_DIR / "logs"
        self.DATABASE_DIR = self.ROOT_DIR / "database"
        self.ASSETS_DIR = self.ROOT_DIR / "assets"
        self.PLUGINS_DIR = self.ROOT_DIR / "plugins"
        self.TESTS_DIR = self.ROOT_DIR / "tests"
        self.DOCS_DIR = self.ROOT_DIR / "docs"

    def create_directories(self) -> None:
        """
        Create all required project directories if they don't exist.
        """

        directories = (
            self.LOGS_DIR,
            self.DATABASE_DIR,
            self.ASSETS_DIR,
            self.PLUGINS_DIR,
            self.TESTS_DIR,
            self.DOCS_DIR,
        )

        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)

    @property
    def log_file(self) -> Path:
        """
        Return the full log file path.
        """
        return self.LOGS_DIR / self.LOG_FILE_NAME


config = AppConfig()
