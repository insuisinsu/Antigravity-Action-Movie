import pytest
from app.contracts.user_contracts import RegisterUserCommand, GetMyProfileQuery, DeactivateMyAccountCommand
from app.ports.in_memory_user_repository import InMemoryUserRepository
from app.events.user_events import UserEventPublisher
from shared.infrastructure.in_memory_event_bus import InMemoryEventBus
from app.application.user_command_service import UserCommandService
from app.application.user_query_service import UserQueryService
from app.domain.user_entities import UserStatus

@pytest.mark.asyncio
async def test_register_user_success():
    repo = InMemoryUserRepository()
    pub = UserEventPublisher(InMemoryEventBus())
    svc = UserCommandService(repo, pub)
    
    user = await svc.register_user(RegisterUserCommand("test@ex.com", "Tester"))
    assert user.email == "test@ex.com"

@pytest.mark.asyncio
async def test_register_user_duplicate():
    repo = InMemoryUserRepository()
    pub = UserEventPublisher(InMemoryEventBus())
    svc = UserCommandService(repo, pub)
    
    await svc.register_user(RegisterUserCommand("test@ex.com", "Tester"))
    with pytest.raises(ValueError):
        await svc.register_user(RegisterUserCommand("test@ex.com", "Tester2"))

@pytest.mark.asyncio
async def test_get_my_profile():
    repo = InMemoryUserRepository()
    pub = UserEventPublisher(InMemoryEventBus())
    svc = UserCommandService(repo, pub)
    q_svc = UserQueryService(repo)
    
    user = await svc.register_user(RegisterUserCommand("test@ex.com", "Tester"))
    view = await q_svc.get_my_profile(GetMyProfileQuery(user.user_id))
    assert view.username == "Tester"
