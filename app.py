"""
Suchi OS

Main application entry point.
"""

from __future__ import annotations

import sys

from core.startup import StartupManager


def main() -> int:
    """
    Start Suchi OS.
    """

    startup = StartupManager()

    try:
        assistant = startup.initialize()
        assistant.start()

        input("\nPress ENTER to exit Suchi OS...")

        startup.shutdown()

        return 0

    except KeyboardInterrupt:
        print("\nKeyboard Interrupt detected.")
        startup.shutdown()
        return 0

    except Exception as exc:
        print(f"\nFatal Error: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
