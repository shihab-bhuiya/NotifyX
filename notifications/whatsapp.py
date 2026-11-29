"""WhatsApp notification channel."""

from notifications.base import NotificationChannel


class WhatsAppNotification(NotificationChannel):
    """Simulate sending notifications through WhatsApp."""

    def send_notification(self, message: str) -> str:
        """Return a result describing the simulated WhatsApp delivery."""
        message = self._validate_message(message)
        return f"WhatsApp notification sent: {message}"
