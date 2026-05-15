from typing import Protocol, Optional
from app.domain.user_entities import UserProfile

class UserRepositoryPort(Protocol):
    async def save(self, user: UserProfile) -> None:
        """Persists the user profile."""
        ...

    async def get_by_id(self, user_id: str) -> Optional[UserProfile]:
        """Retrieves a user profile by ID."""
        ...

    async def get_by_email(self, email: str) -> Optional[UserProfile]:
        """Retrieves a user profile by email."""
        ...
