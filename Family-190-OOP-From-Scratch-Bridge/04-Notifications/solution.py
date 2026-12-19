"""Notifications -- Family 190, Assessment 04 (solution)."""

from abc import ABC, abstractmethod


class Notification(ABC):
    """The club's rule: every notification carries a message and can send."""

    def __init__(self, message):
        """Initialize a notification with the message it will deliver.

        Args:
            message (str): The message to deliver.
        """
        self.message = message

    @abstractmethod
    def send(self):
        """Deliver the message in this notification's own way."""
        pass


class EmailNotification(Notification):
    """A notification delivered by email."""

    def send(self):
        """Print the email line for this message."""
        print(f"Email: {self.message}")


class SMSNotification(Notification):
    """A notification delivered by SMS."""

    def send(self):
        """Print the SMS line for this message."""
        print(f"SMS: {self.message}")


if __name__ == "__main__":
    welcome = EmailNotification("Welcome to the club!")
    notice = SMSNotification("Meeting at noon.")

    welcome.send()
    notice.send()
