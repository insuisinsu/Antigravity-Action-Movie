from typing import Optional
from app.domain.user_entities import UserProfile
from app.ports.user_repository_port import UserRepositoryPort

class InMemoryUserRepository(UserRepositoryPort):
    def __init__(self):
        self.users = {}

    async def save(self, user: UserProfile) -> None:
        self.users[user.user_id] = user

    async def get_by_id(self, user_id: str) -> Optional[UserProfile]:
        return self.users.get(user_id)

    async def get_by_email(self, email: str) -> Optional[UserProfile]:
        for u in self.users.values():
            if u.email == email:
                return u
        return None
