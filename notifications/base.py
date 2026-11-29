"""Abstract interface shared by all notification channels."""

from abc import ABC, abstractmethod

from models.notification import Notification


class NotificationChannel(ABC):
    """Define the common operation every notification channel must support."""

    @staticmethod
    def _validate_message(message: str) -> str:
        """Validate a message before a channel handles it."""
        return Notification(message).message

    @abstractmethod
    def send_notification(self, message: str) -> str:
        """Send a message through this channel and return a result."""
        raise NotImplementedError
