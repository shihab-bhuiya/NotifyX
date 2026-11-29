"""Service that dispatches messages through notification channels."""

from models.notification import Notification
from notifications.base import NotificationChannel


class NotificationService:
    """Send notifications without depending on a concrete channel."""

    def send(self, channel: NotificationChannel, message: str) -> str:
        """Validate and send a message through the supplied channel.

        The channel is injected as an argument, so any implementation of
        NotificationChannel can be used without changing this service.
        """
        if not isinstance(channel, NotificationChannel):
            raise TypeError("channel must be a NotificationChannel instance.")

        notification = Notification(message)
        return channel.send_notification(notification.message)
