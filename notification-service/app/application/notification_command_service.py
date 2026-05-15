import uuid
from datetime import datetime
from app.contracts.notification_contracts import (
    DispatchNotificationCommand, SaveNotificationLogCommand, MarkNotificationAsReadCommand
)
from app.domain.notification_entities import NotificationLog
from app.ports.notification_ports import NotificationRepositoryPort, NotificationDispatchPort

class NotificationCommandService:
    def __init__(self, repo: NotificationRepositoryPort, dispatch: NotificationDispatchPort):
        self.repo = repo
        self.dispatch = dispatch

    async def dispatch_notification(self, command: DispatchNotificationCommand) -> None:
        # Delegate channel delivery
        await self.dispatch.send_notification(command)
        
        # Save log
        log_cmd = SaveNotificationLogCommand(
            user_id=command.user_id,
            channel=command.channel,
            message=command.message
        )
        await self.save_notification_log(log_cmd)

    async def save_notification_log(self, command: SaveNotificationLogCommand) -> NotificationLog:
        log = NotificationLog(
            notification_id=str(uuid.uuid4()),
            user_id=command.user_id,
            channel=command.channel,
            message=command.message,
            created_at=datetime.utcnow().isoformat()
        )
        await self.repo.save(log)
        return log

    async def mark_notification_as_read(self, command: MarkNotificationAsReadCommand) -> NotificationLog:
        log = await self.repo.get_by_id(command.notification_id)
        if not log or log.user_id != command.user_id:
            raise ValueError("Notification not found or unauthorized")
        log.is_read = True
        await self.repo.save(log)
        return log
