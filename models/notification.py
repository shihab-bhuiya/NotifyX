"""Notification message model and input validation."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Notification:
    """Represent a validated notification message."""

    message: str

    def __post_init__(self) -> None:
        """Reject values that cannot be sent as a notification."""
        if not isinstance(self.message, str):
            raise TypeError("Notification message must be a string.")
        if not self.message.strip():
            raise ValueError("Notification message must not be empty.")
