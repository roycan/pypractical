# Notifications

## Story

The club sends two kinds of notification: an email and an SMS. Both carry the
same message, but each delivers it in its own way. The club also wants its
rule written down in code: every notification carries a message and can send
itself — and there is no such thing as a notification that cannot send.
Python should refuse to build one.

## Task

Write the `Notification` abstract class and the `EmailNotification` and
`SMSNotification` classes from scratch, including the imports.
`starter.py` gives you nothing.

## Class Specification

### Notification

An abstract base class: the club's rule for what every notification is. It
owns the shared message initialization — `Notification(message)` stores the
message — and its subclasses inherit that constructor rather than rewriting
it.

### EmailNotification · SMSNotification

Concrete notifications: each one is a `Notification` that knows how to send
its message in its own channel.

## Required Methods

### Notification.send() — abstract

Declared with `@abstractmethod` on `Notification`.

Behavior: `Notification` itself cannot be created — attempting it raises
`TypeError`. A subclass that does not implement `send()` cannot be created
either: attempting it raises `TypeError` too.

### EmailNotification.send() · SMSNotification.send()

Parameters: none besides `self`.

Returns: nothing. Each prints exactly one line and nothing else:

- EmailNotification: `Email: <message>`
- SMSNotification: `SMS: <message>`

## Constraints

- `Notification` must be a real abstract class: import `ABC` and
  `abstractmethod` from the `abc` module, declare `class Notification(ABC):`
  and mark `send()` with `@abstractmethod`.
- The subclasses inherit `Notification`'s constructor; do not rewrite it.
- Only the two concrete classes may be created; `Notification` may not.
- No other imports, no file handling.
- Write your classes in `starter.py` as submitted; the submitted file is the
  whole submission.

## Example

```python
welcome = EmailNotification("Welcome to the club!")
notice = SMSNotification("Meeting at noon.")

welcome.send()
notice.send()
```

Output

```text
Email: Welcome to the club!
SMS: Meeting at noon.
```

## Explanation

Both notifications were built with the same constructor their abstract parent
owns, so each one already holds its message. `send()` is the contract: each
concrete class implements it in its own way, printing its own channel line
with its own message. `Notification` on its own is only the rule, so Python
refuses to build one.

## Hint

1. Start with `from abc import ABC, abstractmethod`, then
   `class Notification(ABC):`.
2. `Notification.__init__(self, message)` stores the message; `send` is the
   abstract method — mark it with `@abstractmethod` and give it `pass` as
   its body, because only the subclasses will ever run it.
3. Each subclass inherits `Notification` and implements `send()` with one
   `print` f-string.
