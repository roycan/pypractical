"""Unit tests for Notifications -- Family 190, Assessment 04."""

import contextlib
import io
import unittest

try:
    from solution import Notification, EmailNotification, SMSNotification
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


def _capture(action):
    """Run action while capturing everything it prints.

    Args:
        action: A zero-argument callable to run.

    Returns:
        tuple: What action returned, and everything it printed.
    """
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        result = action()
    return result, buffer.getvalue()


class TestNotifications(unittest.TestCase):

    # --- Basic ---

    def test_notification_cannot_be_created(self):
        # Published: Notification itself cannot be created.
        with self.assertRaises(TypeError):
            Notification("anything")

    def test_subclass_without_send_cannot_be_created(self):
        # Published: a subclass that does not implement send() cannot be
        # created either. Bare is defined here so the student's file is
        # never asked for a class this problem does not publish.
        class Bare(Notification):
            pass

        with self.assertRaises(TypeError):
            Bare("anything")

    # --- Typical ---

    def test_send_is_declared_abstract(self):
        # The non-vacuity guard: TypeError alone could be raised for the
        # wrong reason (e.g. a constructor that requires an argument).
        self.assertIn("send", Notification.__abstractmethods__)

    def test_children_are_notifications(self):
        self.assertTrue(issubclass(EmailNotification, Notification))
        self.assertTrue(issubclass(SMSNotification, Notification))

    def test_email_prints_its_message(self):
        welcome = EmailNotification("Welcome to the club!")
        _, output = _capture(welcome.send)

        self.assertEqual(output, "Email: Welcome to the club!\n")

    def test_sms_prints_its_message(self):
        notice = SMSNotification("Meeting at noon.")
        _, output = _capture(notice.send)

        self.assertEqual(output, "SMS: Meeting at noon.\n")

    # --- Hidden ---

    def test_each_notification_delivers_its_own_message(self):
        news = EmailNotification("Different news.")
        _, output = _capture(news.send)

        self.assertEqual(output, "Email: Different news.\n")


# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
