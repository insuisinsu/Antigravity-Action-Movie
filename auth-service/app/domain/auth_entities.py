from dataclasses import dataclass
from enum import Enum
from typing import Optional
from datetime import datetime

class CredentialStatus(str, Enum):
    ACTIVE = "ACTIVE"
    DEACTIVATED = "DEACTIVATED"

@dataclass
class Credential:
    user_id: str
    password_hash: str
    role: str = "USER"
    status: CredentialStatus = CredentialStatus.ACTIVE

@dataclass
class RefreshToken:
    token_id: str
    user_id: str
    expires_at: datetime
    revoked: bool = False
