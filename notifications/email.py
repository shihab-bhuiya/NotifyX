"""Email notification channel."""

from notifications.base import NotificationChannel


class EmailNotification(NotificationChannel):
    """Simulate sending notifications by email."""

    def send_notification(self, message: str) -> str:
        """Return a result describing the simulated email delivery."""
        message = self._validate_message(message)
        return f"Email notification sent: {message}"
