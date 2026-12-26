# NotifyX — Multi-Channel Notification System
  
NotifyX is a small, API-free demonstration of runtime polymorphism in Python.
Email, SMS, WhatsApp, and push channels all provide the same operation,  
`send_notification(message)`, but each returns a channel-specific result.

## Project structure

```text
Notification system/
├── main.py
├── notifications/
│   ├── __init__.py
│   ├── base.py
│   ├── email.py
│   ├── sms.py
│   ├── whatsapp.py
│   └── push.py
├── services/
│   ├── __init__.py
│   └── notification_service.py
├── models/
│   ├── __init__.py
│   └── notification.py
├── tests/
│   └── test_notifications.py
└── README.md
```

Run commands from the project root (the directory containing `main.py`).

## How polymorphism works

`NotificationChannel` in `notifications/base.py` is an abstract base class
(ABC). Its abstract `send_notification(message)` method is a contract: every
concrete channel must implement that operation before it can be instantiated.

`EmailNotification`, `SMSNotification`, `WhatsAppNotification`, and
`PushNotification` inherit from `NotificationChannel`. Each overrides
`send_notification()` to return a different result. That is **method
overriding**.

In `main.py`, one list holds instances of all four classes. The loop calls
`service.send(channel, message)` for each one. The service calls
`channel.send_notification(message)` without checking the concrete class.
Python chooses the implementation belonging to the actual object at runtime.
That is **runtime polymorphism**.

Think of the abstract class as a universal remote's expected button: every
device must respond to the same "power" command, but a TV and a speaker perform
different actions. The service is the person pressing the button; it does not
need to know the internal details of each device.

## File responsibilities and OOP concepts

- **`notifications/base.py`** defines the shared abstract interface and a
  protected message-validation helper. It uses `ABC` and `@abstractmethod` so
  incomplete channel classes cannot be instantiated. This is the parent class
  inherited by all concrete channels.
- **`notifications/email.py`, `sms.py`, `whatsapp.py`, and `push.py`** each
  represent one delivery channel. Their classes inherit from
  `NotificationChannel` and override `send_notification()`. The different
  method results are the channel-specific behavior used by polymorphism.
- **`models/notification.py`** represents a message as an immutable
  `Notification` data object and validates its content. Non-string messages
  raise `TypeError`; empty or whitespace-only messages raise `ValueError`.
- **`services/notification_service.py`** contains the dispatch use case. Its
  `send(channel, message)` method receives a channel object as a parameter
  (dependency injection), checks that it implements `NotificationChannel`,
  validates the message, then delegates to the shared method. It does not
  branch on Email, SMS, WhatsApp, or Push.
- **`main.py`** is the runnable demonstration. It creates one service and a
  list of different channel instances, then sends the same message through
  each.
- **`tests/test_notifications.py`** checks each channel, service delegation,
  invalid messages, unsupported channels, and the abstract-class contract.
- **`notifications/__init__.py`, `services/__init__.py`, and
  `models/__init__.py`** mark their directories as Python packages.

### Why not use an `if`/`elif` chain?

An `if`/`elif` service would need to know about every channel type and would
need editing whenever a new one is added. Here, a new channel can inherit from
`NotificationChannel` and implement `send_notification()`; the service's
dispatch logic stays unchanged. All channel objects are used through the same
contract, which keeps responsibilities separate and makes the code easier to
extend and test.

## Run the demo

```console
python main.py
```

Expected output:

```text
Email notification sent: Your order has been shipped!
SMS notification sent: Your order has been shipped!
WhatsApp notification sent: Your order has been shipped!
Push notification sent: Your order has been shipped!
```

## Run the tests

Install pytest if it is not already available, then run:

```console
python -m pytest
```

This project simulates delivery only; it uses no paid services, messaging APIs,
or credentials.
