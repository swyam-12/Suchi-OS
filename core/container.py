"""
core/container.py

Simple dependency injection container for Suchi OS.

Responsibilities:
- Register shared services
- Resolve services
- Avoid global singletons
"""

from __future__ import annotations

from typing import Any


class ServiceContainer:
    """
    Stores shared application services.
    """

    def __init__(self) -> None:
        self._services: dict[str, Any] = {}

    def register(self, name: str, service: Any) -> None:
        """
        Register a service instance.
        """
        self._services[name] = service

    def resolve(self, name: str) -> Any:
        """
        Retrieve a previously registered service.
        """
        if name not in self._services:
            raise KeyError(f"Service '{name}' is not registered.")

        return self._services[name]

    def exists(self, name: str) -> bool:
        """
        Check whether a service exists.
        """
        return name in self._services