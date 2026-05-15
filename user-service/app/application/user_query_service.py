from typing import Optional
from app.contracts.user_contracts import (
    GetMyProfileQuery, GetUserSummaryQuery, CheckUserExistsQuery,
    GetUserStatusQuery, UserProfileView, UserSummaryView,
    UserExistsResult, UserStatusResult
)
from app.ports.user_repository_port import UserRepositoryPort

class UserQueryService:
    def __init__(self, repository: UserRepositoryPort):
        self.repository = repository

    async def get_my_profile(self, query: GetMyProfileQuery) -> Optional[UserProfileView]:
        user = await self.repository.get_by_id(query.user_id)
        if not user:
            return None
        return UserProfileView(
            user_id=user.user_id,
            email=user.email,
            username=user.username,
            profile_image_url=user.profile_image_url,
            status=user.status
        )

    async def get_user_summary(self, query: GetUserSummaryQuery) -> Optional[UserSummaryView]:
        user = await self.repository.get_by_id(query.user_id)
        if not user:
            return None
        return UserSummaryView(
            user_id=user.user_id,
            username=user.username,
            profile_image_url=user.profile_image_url
        )

    async def check_user_exists(self, query: CheckUserExistsQuery) -> UserExistsResult:
        user = await self.repository.get_by_id(query.user_id)
        return UserExistsResult(exists=user is not None)

    async def get_user_status(self, query: GetUserStatusQuery) -> Optional[UserStatusResult]:
        user = await self.repository.get_by_id(query.user_id)
        if not user:
            return None
        return UserStatusResult(status=user.status)
