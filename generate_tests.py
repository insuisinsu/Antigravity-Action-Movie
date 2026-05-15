import os

base_dir = "/home/ubuntu/Antigravity/movie-collection-system"

services = [
    "movie-service", "user-service", "auth-service", 
    "collection-service", "review-service", "search-service", 
    "notification-service"
]

conftest_content = """import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
service_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

if project_root not in sys.path:
    sys.path.insert(0, project_root)
if service_root not in sys.path:
    sys.path.insert(0, service_root)

import pytest

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"
"""

tests = {}

tests["movie-service"] = """import pytest
from app.domain.movie_entities import MovieStatus
from app.contracts.movie_contracts import CreateMovieCommand, DeactivateMovieCommand, GetMovieDetailQuery, ImportMovieCommand
from app.ports.in_memory_movie_repository import InMemoryMovieRepository
from app.events.movie_events import MovieEventPublisher
from shared.infrastructure.in_memory_event_bus import InMemoryEventBus
from app.application.movie_command_service import MovieCommandService
from app.application.movie_query_service import MovieQueryService
from app.application.movie_import_service import MovieImportService
from app.ports.external_movie_provider_port import ExternalMovieProviderPort
from app.contracts.movie_contracts import ExternalMovieMetadata

class MockExternalProvider(ExternalMovieProviderPort):
    async def fetch_movie_metadata(self, external_id):
        if external_id == "tt123":
            return ExternalMovieMetadata("tt123", "Matrix", "Good", 1999, [])
        return None

@pytest.mark.asyncio
async def test_create_movie_success():
    repo = InMemoryMovieRepository()
    bus = InMemoryEventBus()
    pub = MovieEventPublisher(bus)
    svc = MovieCommandService(repo, pub)
    
    movie = await svc.create_movie(CreateMovieCommand("Avatar", "Blue aliens", 2009))
    assert movie.title == "Avatar"
    assert len(repo.movies) == 1

@pytest.mark.asyncio
async def test_create_movie_duplicate():
    repo = InMemoryMovieRepository()
    bus = InMemoryEventBus()
    pub = MovieEventPublisher(bus)
    svc = MovieCommandService(repo, pub)
    
    await svc.create_movie(CreateMovieCommand("Avatar", "Blue aliens", 2009))
    with pytest.raises(ValueError):
        await svc.create_movie(CreateMovieCommand("Avatar", "Different", 2010))

@pytest.mark.asyncio
async def test_deactivate_movie():
    repo = InMemoryMovieRepository()
    bus = InMemoryEventBus()
    pub = MovieEventPublisher(bus)
    svc = MovieCommandService(repo, pub)
    
    movie = await svc.create_movie(CreateMovieCommand("Avatar", "Blue aliens", 2009))
    await svc.deactivate_movie(DeactivateMovieCommand(movie.movie_id))
    
    deactivated = await repo.get_by_id(movie.movie_id)
    assert deactivated.status == MovieStatus.INACTIVE

@pytest.mark.asyncio
async def test_get_movie_detail():
    repo = InMemoryMovieRepository()
    svc = MovieQueryService(repo)
    
    res = await svc.get_movie_detail(GetMovieDetailQuery("nonexistent"))
    assert res is None

@pytest.mark.asyncio
async def test_import_movie_success():
    repo = InMemoryMovieRepository()
    bus = InMemoryEventBus()
    pub = MovieEventPublisher(bus)
    cmd_svc = MovieCommandService(repo, pub)
    q_svc = MovieQueryService(repo)
    provider = MockExternalProvider()
    
    import_svc = MovieImportService(provider, cmd_svc, q_svc)
    
    movie = await import_svc.import_movie_from_external_source(ImportMovieCommand("tt123"))
    assert movie.title == "Matrix"

@pytest.mark.asyncio
async def test_import_movie_duplicate():
    repo = InMemoryMovieRepository()
    bus = InMemoryEventBus()
    pub = MovieEventPublisher(bus)
    cmd_svc = MovieCommandService(repo, pub)
    q_svc = MovieQueryService(repo)
    provider = MockExternalProvider()
    import_svc = MovieImportService(provider, cmd_svc, q_svc)
    
    await import_svc.import_movie_from_external_source(ImportMovieCommand("tt123"))
    with pytest.raises(ValueError):
        await import_svc.import_movie_from_external_source(ImportMovieCommand("tt123"))
"""

tests["user-service"] = """import pytest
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
"""

tests["auth-service"] = """import pytest
from app.contracts.auth_contracts import LoginUserCommand, RefreshAccessTokenCommand
from app.ports.in_memory_auth_repos import InMemoryCredentialRepository, InMemoryTokenRepository
from app.application.auth_command_service import AuthCommandService
from app.application.auth_event_handler import AuthEventHandler
from app.domain.auth_entities import Credential, CredentialStatus, RefreshToken
from shared.contracts.event_envelope import EventEnvelope
import datetime

class MockTokenProvider:
    async def generate_access_token(self, u, r): return "access"
    async def generate_refresh_token(self, u): return "refresh"
    async def decode_refresh_token(self, t): return {"token_id": "t1"}

@pytest.mark.asyncio
async def test_login_success():
    cred_repo = InMemoryCredentialRepository()
    tok_repo = InMemoryTokenRepository()
    await cred_repo.save(Credential("u1", "hash_pw"))
    svc = AuthCommandService(cred_repo, tok_repo, MockTokenProvider())
    
    pair = await svc.login_user(LoginUserCommand("u1", "pw"))
    assert pair.access_token == "access"

@pytest.mark.asyncio
async def test_login_invalid():
    cred_repo = InMemoryCredentialRepository()
    tok_repo = InMemoryTokenRepository()
    await cred_repo.save(Credential("u1", "hash_pw"))
    svc = AuthCommandService(cred_repo, tok_repo, MockTokenProvider())
    
    with pytest.raises(ValueError):
        await svc.login_user(LoginUserCommand("u1", "wrong_pw"))

@pytest.mark.asyncio
async def test_auth_event_handler_idempotency():
    cred_repo = InMemoryCredentialRepository()
    handler = AuthEventHandler(cred_repo)
    ev = EventEnvelope("ev1", "UserCreated", datetime.datetime.utcnow(), "test", {"user_id": "u1"})
    
    await handler.create_credential_for_user(ev)
    assert len(cred_repo.credentials) == 1
    
    # Second time should be idempotent
    await handler.create_credential_for_user(ev)
    assert len(cred_repo.credentials) == 1
"""

tests["collection-service"] = """import pytest
from app.contracts.collection_contracts import AddMovieToCollectionCommand, CreateCollectionCommand, GetCollectionDetailQuery
from app.ports.in_memory_collection_repo import InMemoryCollectionRepository
from app.events.collection_events import CollectionEventPublisher
from shared.infrastructure.in_memory_event_bus import InMemoryEventBus
from app.application.collection_command_service import CollectionCommandService
from app.application.collection_query_service import CollectionQueryService
from app.ports.collection_ports import MovieValidationPort

class MockMovieValidator(MovieValidationPort):
    async def verify_movie_exists_for_collection(self, m): return m == "m1"

@pytest.mark.asyncio
async def test_add_movie_success():
    repo = InMemoryCollectionRepository()
    pub = CollectionEventPublisher(InMemoryEventBus())
    svc = CollectionCommandService(repo, MockMovieValidator(), pub)
    
    col = await svc.create_collection(CreateCollectionCommand("u1", "My Col", ""))
    updated = await svc.add_movie_to_collection(AddMovieToCollectionCommand(col.collection_id, "u1", "m1"))
    assert len(updated.items) == 1

@pytest.mark.asyncio
async def test_add_movie_duplicate():
    repo = InMemoryCollectionRepository()
    pub = CollectionEventPublisher(InMemoryEventBus())
    svc = CollectionCommandService(repo, MockMovieValidator(), pub)
    
    col = await svc.create_collection(CreateCollectionCommand("u1", "My Col", ""))
    await svc.add_movie_to_collection(AddMovieToCollectionCommand(col.collection_id, "u1", "m1"))
    with pytest.raises(ValueError):
        await svc.add_movie_to_collection(AddMovieToCollectionCommand(col.collection_id, "u1", "m1"))

@pytest.mark.asyncio
async def test_add_movie_unauthorized():
    repo = InMemoryCollectionRepository()
    pub = CollectionEventPublisher(InMemoryEventBus())
    svc = CollectionCommandService(repo, MockMovieValidator(), pub)
    
    col = await svc.create_collection(CreateCollectionCommand("u1", "My Col", ""))
    with pytest.raises(ValueError):
        await svc.add_movie_to_collection(AddMovieToCollectionCommand(col.collection_id, "u2", "m1"))
"""

tests["review-service"] = """import pytest
from app.contracts.review_contracts import CreateReviewCommand, CreateOrUpdateRatingCommand, GetRatingSummaryByMovieQuery
from app.ports.review_ports import InMemoryReviewRepository, InMemoryRatingRepository, MovieValidationPort
from app.events.review_events import ReviewEventPublisher
from shared.infrastructure.in_memory_event_bus import InMemoryEventBus
from app.application.review_command_service import ReviewCommandService
from app.application.rating_command_service import RatingCommandService
from app.application.review_query_service import ReviewQueryService

class MockMovieValidator(MovieValidationPort):
    async def verify_movie_exists_for_review(self, m): return True

@pytest.mark.asyncio
async def test_create_review():
    repo = InMemoryReviewRepository()
    pub = ReviewEventPublisher(InMemoryEventBus())
    svc = ReviewCommandService(repo, MockMovieValidator(), pub)
    
    rev = await svc.create_review(CreateReviewCommand("m1", "u1", "Great"))
    assert rev.content == "Great"

@pytest.mark.asyncio
async def test_rating_average():
    repo = InMemoryRatingRepository()
    pub = ReviewEventPublisher(InMemoryEventBus())
    svc = RatingCommandService(repo, MockMovieValidator(), pub)
    q_svc = ReviewQueryService(InMemoryReviewRepository(), repo)
    
    await svc.create_or_update_rating(CreateOrUpdateRatingCommand("m1", "u1", 4.0))
    await svc.create_or_update_rating(CreateOrUpdateRatingCommand("m1", "u2", 5.0))
    await svc.create_or_update_rating(CreateOrUpdateRatingCommand("m1", "u1", 3.0)) # update
    
    summary = await q_svc.get_rating_summary_by_movie(GetRatingSummaryByMovieQuery("m1"))
    assert summary.rating_count == 2
    assert summary.average_score == 4.0
"""

tests["search-service"] = """import pytest
from app.contracts.search_contracts import SearchMoviesCompositeFilterQuery
from app.ports.search_ports import InMemorySearchIndexRepository
from app.application.search_query_service import SearchQueryService
from app.application.search_index_event_handler import SearchIndexEventHandler
from shared.contracts.event_envelope import EventEnvelope
import datetime

@pytest.mark.asyncio
async def test_search_index_event_handler():
    repo = InMemorySearchIndexRepository()
    handler = SearchIndexEventHandler(repo)
    q_svc = SearchQueryService(repo)
    
    ev = EventEnvelope("ev1", "MovieCreated", datetime.datetime.utcnow(), "movie", 
                       {"movie_id": "m1", "title": "Inception", "release_year": 2010})
    await handler.handle_movie_created(ev)
    
    res = await q_svc.search_movies_with_composite_filter(SearchMoviesCompositeFilterQuery(keyword="incept"))
    assert len(res) == 1
    
    # review count
    ev2 = EventEnvelope("ev2", "ReviewDeleted", datetime.datetime.utcnow(), "review", {"movie_id": "m1"})
    await handler.handle_review_deleted(ev2)
    doc = await repo.get_document("m1")
    assert doc.review_count == 0
"""

tests["notification-service"] = """import pytest
from app.contracts.notification_contracts import DispatchNotificationCommand, GetMyNotificationsQuery
from app.ports.notification_ports import InMemoryNotificationRepository, NotificationDispatchPort
from app.application.notification_command_service import NotificationCommandService
from app.application.notification_query_service import NotificationQueryService
from app.application.notification_event_handler import NotificationEventHandler
from shared.contracts.event_envelope import EventEnvelope
import datetime

class MockDispatch(NotificationDispatchPort):
    async def send_notification(self, cmd): pass

@pytest.mark.asyncio
async def test_dispatch_and_query():
    repo = InMemoryNotificationRepository()
    svc = NotificationCommandService(repo, MockDispatch())
    q_svc = NotificationQueryService(repo)
    
    await svc.dispatch_notification(DispatchNotificationCommand("u1", "EMAIL", "Msg"))
    
    notifs = await q_svc.get_my_notifications(GetMyNotificationsQuery("u1", unread_only=True))
    assert len(notifs) == 1
    
@pytest.mark.asyncio
async def test_event_handler():
    repo = InMemoryNotificationRepository()
    svc = NotificationCommandService(repo, MockDispatch())
    handler = NotificationEventHandler(svc)
    
    ev = EventEnvelope("e1", "UserCreated", datetime.datetime.utcnow(), "user", {"user_id": "u1", "username": "A"})
    await handler.handle_user_created_notification(ev)
    
    assert len(repo.logs) == 1
"""

for service in services:
    test_dir = os.path.join(base_dir, service, "test")
    os.makedirs(test_dir, exist_ok=True)
    
    with open(os.path.join(test_dir, "conftest.py"), "w") as f:
        f.write(conftest_content)
        
    sname = service.replace("-", "_")
    with open(os.path.join(test_dir, f"test_{sname}.py"), "w") as f:
        f.write(tests.get(service, ""))
        
print("Tests generated successfully.")
