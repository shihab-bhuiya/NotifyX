"""SMS notification channel."""

from notifications.base import NotificationChannel


class SMSNotification(NotificationChannel):
    """Simulate sending notifications by SMS."""

    def send_notification(self, message: str) -> str:
        """Return a result describing the simulated SMS delivery."""
        message = self._validate_message(message)
        return f"SMS notification sent: {message}"
