from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class NotificationLog:
    notification_id: str
    user_id: str
    channel: str
    message: str
    is_read: bool = False
    created_at: str = ""
