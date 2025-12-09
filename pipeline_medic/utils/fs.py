"""Filesystem utilities."""

# Stage 1: placeholder

import os
from pathlib import Path
from typing import Optional


def ensure_dir(path: str) -> None:
    """Ensure a directory exists."""
    Path(path).mkdir(parents=True, exist_ok=True)


def cleanup_dir(path: str) -> None:
    """Clean up a directory."""
    pass
