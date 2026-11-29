"""Run the NotifyX multi-channel notification demonstration."""

from notifications.email import EmailNotification
from notifications.push import PushNotification
from notifications.sms import SMSNotification
from notifications.whatsapp import WhatsAppNotification
from services.notification_service import NotificationService


def main() -> None:
    """Send one message through every available notification channel."""
    service = NotificationService()
    channels = [
        EmailNotification(),
        SMSNotification(),
        WhatsAppNotification(),
        PushNotification(),
    ]
    message = "Your order has been shipped!"

    for channel in channels:
        print(service.send(channel, message))


if __name__ == "__main__":
    main()
