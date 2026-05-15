from typing import Protocol


class NotificationDispatchPort(Protocol):
    async def send_notification(self, command: object) -> object:
        """
        Sends a prepared notification through a channel-specific infrastructure adapter.

        The concrete implementation may represent email, push notification, or another
        delivery mechanism, but the application layer should depend only on this contract.
        """
        ...
