from shared.contracts.event_envelope import EventEnvelope
from app.contracts.notification_contracts import DispatchNotificationCommand
from app.application.notification_command_service import NotificationCommandService

class NotificationEventHandler:
    def __init__(self, cmd_service: NotificationCommandService):
        self.cmd_service = cmd_service

    async def handle_user_created_notification(self, event: EventEnvelope) -> None:
        payload = event.payload
        cmd = DispatchNotificationCommand(
            user_id=payload["user_id"],
            channel="EMAIL",
            message=f"Welcome to the platform, {payload['username']}!"
        )
        await self.cmd_service.dispatch_notification(cmd)

    async def handle_collection_created_notification(self, event: EventEnvelope) -> None:
        payload = event.payload
        cmd = DispatchNotificationCommand(
            user_id=payload["owner_id"],
            channel="IN_APP",
            message="Your new collection has been successfully created."
        )
        await self.cmd_service.dispatch_notification(cmd)

    async def handle_collection_item_added_notification(self, event: EventEnvelope) -> None:
        pass # Optional product policy

    async def handle_review_created_notification(self, event: EventEnvelope) -> None:
        pass # Optional product policy

    async def handle_rating_updated_notification(self, event: EventEnvelope) -> None:
        pass # Optional product policy
