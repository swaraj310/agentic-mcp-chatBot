"""
Message Models

Used for:
- UI rendering
- Memory persistence
- Future database storage
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class ChatMessage:
    role: str
    content: str
    timestamp: str

    @classmethod
    def create(
        cls,
        role: str,
        content: str
    ):
        return cls(
            role=role,
            content=content,
            timestamp=datetime.now().isoformat()
        )


@dataclass
class UserPreference:
    value: str
    timestamp: str

    @classmethod
    def create(
        cls,
        value: str
    ):
        return cls(
            value=value,
            timestamp=datetime.now().isoformat()
        )


@dataclass
class ProjectInfo:
    name: str
    timestamp: str

    @classmethod
    def create(
        cls,
        name: str
    ):
        return cls(
            name=name,
            timestamp=datetime.now().isoformat()
        )