from dataclasses import dataclass

# Commands
@dataclass
class DispatchNotificationCommand:
    user_id: str
    channel: str
    message: str

@dataclass
class SaveNotificationLogCommand:
    user_id: str
    channel: str
    message: str

@dataclass
class MarkNotificationAsReadCommand:
    notification_id: str
    user_id: str

# Queries
@dataclass
class GetMyNotificationsQuery:
    user_id: str
    unread_only: bool = False
    limit: int = 20
    offset: int = 0

# Views
@dataclass
class NotificationView:
    notification_id: str
    channel: str
    message: str
    is_read: bool
    created_at: str
