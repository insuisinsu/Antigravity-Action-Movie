import uuid
from app.contracts.user_contracts import (
    RegisterUserCommand, UpdateMyProfileCommand,
    DeactivateMyAccountCommand, UpdateProfileImageCommand
)
from app.domain.user_entities import UserProfile, UserStatus
from app.ports.user_repository_port import UserRepositoryPort
from app.events.user_events import UserEventPublisher

class UserCommandService:
    def __init__(self, repository: UserRepositoryPort, event_publisher: UserEventPublisher):
        self.repository = repository
        self.event_publisher = event_publisher

    async def register_user(self, command: RegisterUserCommand) -> UserProfile:
        existing = await self.repository.get_by_email(command.email)
        if existing:
            raise ValueError("Email already in use")

        user = UserProfile(
            user_id=str(uuid.uuid4()),
            email=command.email,
            username=command.username
        )
        await self.repository.save(user)

        await self.event_publisher.publish_user_created_event({
            "user_id": user.user_id,
            "email": user.email,
            "username": user.username
        })
        return user

    async def update_my_profile(self, command: UpdateMyProfileCommand) -> UserProfile:
        user = await self.repository.get_by_id(command.user_id)
        if not user:
            raise ValueError("User not found")
        
        if command.username:
            user.username = command.username

        await self.repository.save(user)
        await self.event_publisher.publish_user_updated_event({"user_id": user.user_id})
        return user

    async def deactivate_my_account(self, command: DeactivateMyAccountCommand) -> UserProfile:
        user = await self.repository.get_by_id(command.user_id)
        if not user:
            raise ValueError("User not found")

        user.status = UserStatus.DEACTIVATED
        await self.repository.save(user)

        await self.event_publisher.publish_user_deactivated_event({"user_id": user.user_id})
        return user

    async def update_profile_image(self, command: UpdateProfileImageCommand) -> UserProfile:
        user = await self.repository.get_by_id(command.user_id)
        if not user:
            raise ValueError("User not found")

        user.profile_image_url = command.image_url
        await self.repository.save(user)

        await self.event_publisher.publish_user_updated_event({"user_id": user.user_id})
        return user
