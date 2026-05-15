import pytest
from app.contracts.notification_contracts import DispatchNotificationCommand, GetMyNotificationsQuery
from app.ports.notification_ports import InMemoryNotificationRepository, NotificationDispatchPort
from app.application.notification_command_service import NotificationCommandService
from app.application.notification_query_service import NotificationQueryService
from app.application.notification_event_handler import NotificationEventHandler
from shared.contracts.event_envelope import EventEnvelope
import datetime

class MockDispatch(NotificationDispatchPort):
    async def send_notification(self, cmd): pass

@pytest.mark.asyncio
async def test_dispatch_and_query():
    repo = InMemoryNotificationRepository()
    svc = NotificationCommandService(repo, MockDispatch())
    q_svc = NotificationQueryService(repo)
    
    await svc.dispatch_notification(DispatchNotificationCommand("u1", "EMAIL", "Msg"))
    
    notifs = await q_svc.get_my_notifications(GetMyNotificationsQuery("u1", unread_only=True))
    assert len(notifs) == 1
    
@pytest.mark.asyncio
async def test_event_handler():
    repo = InMemoryNotificationRepository()
    svc = NotificationCommandService(repo, MockDispatch())
    handler = NotificationEventHandler(svc)
    
    ev = EventEnvelope("e1", "UserCreated", datetime.datetime.utcnow(), "user", {"user_id": "u1", "username": "A"})
    await handler.handle_user_created_notification(ev)
    
    assert len(repo.logs) == 1
