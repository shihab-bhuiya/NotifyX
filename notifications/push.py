"""Push notification channel."""

from notifications.base import NotificationChannel


class PushNotification(NotificationChannel):
    """Simulate sending notifications as push messages."""

    def send_notification(self, message: str) -> str:
        """Return a result describing the simulated push delivery."""
        message = self._validate_message(message)
        return f"Push notification sent: {message}"
