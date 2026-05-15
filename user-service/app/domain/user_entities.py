from dataclasses import dataclass
from enum import Enum
from typing import Optional

class UserStatus(str, Enum):
    ACTIVE = "ACTIVE"
    DEACTIVATED = "DEACTIVATED"

@dataclass
class UserProfile:
    user_id: str
    email: str
    username: str
    status: UserStatus = UserStatus.ACTIVE
    profile_image_url: Optional[str] = None
