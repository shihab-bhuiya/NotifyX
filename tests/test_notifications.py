"""Tests for notification channels and their service."""

from typing import cast

import pytest

from models.notification import Notification
from notifications.base import NotificationChannel
from notifications.email import EmailNotification
from notifications.push import PushNotification
from notifications.sms import SMSNotification
from notifications.whatsapp import WhatsAppNotification
from services.notification_service import NotificationService


@pytest.mark.parametrize(
    ("channel", "expected"),
    [
        (EmailNotification(), "Email notification sent: Hello"),
        (SMSNotification(), "SMS notification sent: Hello"),
        (WhatsAppNotification(), "WhatsApp notification sent: Hello"),
        (PushNotification(), "Push notification sent: Hello"),
    ],
)
def test_channels_send_notification(channel: NotificationChannel, expected: str) -> None:
    """Each channel implements the shared send operation."""
    assert channel.send_notification("Hello") == expected


def test_notification_rejects_non_string_message() -> None:
    """A message must be text."""
    with pytest.raises(TypeError, match="must be a string"):
        Notification(cast(str, 123))


@pytest.mark.parametrize("message", ["", " ", "\t\n"])
def test_notification_rejects_blank_message(message: str) -> None:
    """A message containing only whitespace is not sendable."""
    with pytest.raises(ValueError, match="must not be empty"):
        Notification(message)


def test_service_sends_using_injected_channel() -> None:
    """The service delegates to the channel supplied by its caller."""
    service = NotificationService()

    result = service.send(EmailNotification(), "Hello")

    assert result == "Email notification sent: Hello"


@pytest.mark.parametrize(
    "channel",
    [
        EmailNotification(),
        SMSNotification(),
        WhatsAppNotification(),
        PushNotification(),
    ],
)
def test_service_works_with_every_channel(channel: NotificationChannel) -> None:
    """The same service call supports all channel implementations."""
    service = NotificationService()

    assert service.send(channel, "Hello").endswith("sent: Hello")


def test_service_rejects_unsupported_channel() -> None:
    """Objects outside the channel interface are rejected explicitly."""
    service = NotificationService()
    unsupported_channel = cast(NotificationChannel, object())

    with pytest.raises(TypeError, match="channel must be a NotificationChannel"):
        service.send(unsupported_channel, "Hello")


@pytest.mark.parametrize("message", ["", "  "])
def test_service_rejects_blank_message(message: str) -> None:
    """Invalid messages are rejected before channel dispatch."""
    with pytest.raises(ValueError, match="must not be empty"):
        NotificationService().send(EmailNotification(), message)


def test_notification_channel_is_abstract() -> None:
    """The abstract base class cannot be instantiated without an override."""
    with pytest.raises(TypeError):
        NotificationChannel()
