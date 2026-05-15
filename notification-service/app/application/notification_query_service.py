from typing import List
from app.contracts.notification_contracts import GetMyNotificationsQuery, NotificationView
from app.ports.notification_ports import NotificationRepositoryPort

class NotificationQueryService:
    def __init__(self, repo: NotificationRepositoryPort):
        self.repo = repo

    async def get_my_notifications(self, query: GetMyNotificationsQuery) -> List[NotificationView]:
        logs = await self.repo.get_by_user_id(query.user_id)
        
        # apply filters
        if query.unread_only:
            logs = [l for l in logs if not l.is_read]
            
        # apply sorting (newest first)
        logs.sort(key=lambda x: x.created_at, reverse=True)
        
        # apply pagination
        logs = logs[query.offset : query.offset + query.limit]
        
        return [
            NotificationView(
                notification_id=l.notification_id,
                channel=l.channel,
                message=l.message,
                is_read=l.is_read,
                created_at=l.created_at
            ) for l in logs
        ]
