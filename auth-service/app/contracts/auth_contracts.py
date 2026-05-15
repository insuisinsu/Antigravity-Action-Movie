from dataclasses import dataclass
from typing import Optional

# Commands
@dataclass
class LoginUserCommand:
    user_id: str
    password_raw: str

@dataclass
class LogoutUserCommand:
    refresh_token: str

@dataclass
class RefreshAccessTokenCommand:
    refresh_token: str

@dataclass
class UpdateUserRoleCommand:
    user_id: str
    new_role: str

# Queries
@dataclass
class VerifyAccessTokenQuery:
    access_token: str

@dataclass
class GetUserRoleQuery:
    user_id: str

@dataclass
class ValidatePasswordQuery:
    user_id: str
    password_raw: str

@dataclass
class IsTokenRevokedQuery:
    token_id: str

# Views / Results
@dataclass
class TokenPairView:
    access_token: str
    refresh_token: str

@dataclass
class AuthContextView:
    user_id: str
    role: str

@dataclass
class RoleView:
    role: str

@dataclass
class ValidationResult:
    is_valid: bool

@dataclass
class RevocationResult:
    is_revoked: bool
