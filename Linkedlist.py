"""Implementasi Single Linked List manual untuk riwayat aktivitas."""

from __future__ import annotations

from datetime import datetime
from typing import Iterator, Optional


class ActivityNode:
    """Satu simpul pada Single Linked List riwayat aktivitas."""

    __slots__ = ("activity", "timestamp", "next")

    def __init__(self, activity: str, timestamp: str, next_node: Optional["ActivityNode"] = None) -> None:
        self.activity = activity
        self.timestamp = timestamp
        self.next = next_node
