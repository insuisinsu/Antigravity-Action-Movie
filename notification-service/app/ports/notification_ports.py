from typing import Protocol, List, Optional
from app.domain.notification_entities import NotificationLog

class NotificationRepositoryPort(Protocol):
    async def save(self, log: NotificationLog) -> None: ...
    async def get_by_id(self, notification_id: str) -> Optional[NotificationLog]: ...
    async def get_by_user_id(self, user_id: str) -> List[NotificationLog]: ...

class NotificationDispatchPort(Protocol):
    async def send_notification(self, command: object) -> None: ...

class InMemoryNotificationRepository(NotificationRepositoryPort):
    def __init__(self): self.logs = {}
    async def save(self, log: NotificationLog): self.logs[log.notification_id] = log
    async def get_by_id(self, n_id: str): return self.logs.get(n_id)
    async def get_by_user_id(self, u_id: str): return [l for l in self.logs.values() if l.user_id == u_id]

class DummyNotificationDispatch(NotificationDispatchPort):
    async def send_notification(self, command: object) -> None:
        pass # In a real app, this sends email/push
