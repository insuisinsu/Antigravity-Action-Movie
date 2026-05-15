from dataclasses import dataclass
from typing import Optional
from app.domain.user_entities import UserStatus

# Commands
@dataclass
class RegisterUserCommand:
    email: str
    username: str

@dataclass
class UpdateMyProfileCommand:
    user_id: str
    username: Optional[str] = None

@dataclass
class DeactivateMyAccountCommand:
    user_id: str

@dataclass
class UpdateProfileImageCommand:
    user_id: str
    image_url: str

# Queries
@dataclass
class GetMyProfileQuery:
    user_id: str

@dataclass
class GetUserSummaryQuery:
    user_id: str

@dataclass
class CheckUserExistsQuery:
    user_id: str

@dataclass
class GetUserStatusQuery:
    user_id: str

# Views
@dataclass
class UserProfileView:
    user_id: str
    email: str
    username: str
    profile_image_url: Optional[str]
    status: UserStatus

@dataclass
class UserSummaryView:
    user_id: str
    username: str
    profile_image_url: Optional[str]

@dataclass
class UserExistsResult:
    exists: bool

@dataclass
class UserStatusResult:
    status: UserStatus
