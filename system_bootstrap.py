import asyncio
import uuid
import sys
import os

# Add the project root to sys.path so 'app' and 'shared' imports work.
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# Shared
from shared.infrastructure.in_memory_event_bus import InMemoryEventBus

# Auth Service
from auth_service.app.ports.in_memory_auth_repos import InMemoryCredentialRepository, InMemoryTokenRepository
from auth_service.app.application.auth_command_service import AuthCommandService
from auth_service.app.application.auth_event_handler import AuthEventHandler
from auth_service.app.contracts.auth_contracts import LoginUserCommand

# User Service
from user_service.app.ports.in_memory_user_repository import InMemoryUserRepository
from user_service.app.application.user_command_service import UserCommandService
from user_service.app.events.user_events import UserEventPublisher
from user_service.app.contracts.user_contracts import RegisterUserCommand

# Movie Service
from movie_service.app.ports.in_memory_movie_repository import InMemoryMovieRepository
from movie_service.app.application.movie_command_service import MovieCommandService
from movie_service.app.application.movie_query_service import MovieQueryService
from movie_service.app.events.movie_events import MovieEventPublisher
from movie_service.app.contracts.movie_contracts import CreateMovieCommand

# Search Service
from search_service.app.ports.search_ports import InMemorySearchIndexRepository
from search_service.app.application.search_query_service import SearchQueryService
from search_service.app.application.search_index_event_handler import SearchIndexEventHandler
from search_service.app.contracts.search_contracts import SearchMoviesByKeywordQuery

# Notification Service
from notification_service.app.ports.notification_ports import InMemoryNotificationRepository, DummyNotificationDispatch
from notification_service.app.application.notification_command_service import NotificationCommandService
from notification_service.app.application.notification_event_handler import NotificationEventHandler
from notification_service.app.contracts.notification_contracts import GetMyNotificationsQuery

# Review Service
from review_service.app.ports.review_ports import InMemoryReviewRepository, InMemoryRatingRepository
from review_service.app.application.review_command_service import ReviewCommandService

# Collection Service
from collection_service.app.ports.in_memory_collection_repo import InMemoryCollectionRepository
from collection_service.app.application.collection_command_service import CollectionCommandService

class DummyTokenProvider:
    async def generate_access_token(self, user_id, role): return "dummy_access"
    async def generate_refresh_token(self, user_id): return "dummy_refresh"
    async def verify_access_token(self, token): return {"user_id": "1", "role": "USER"}
    async def decode_refresh_token(self, token): return {"token_id": "t1", "user_id": "1"}

class SystemBootstrap:
    def __init__(self):
        # 1. Event Bus
        self.event_bus = InMemoryEventBus()

        # 2. Ports & Repositories
        self.auth_cred_repo = InMemoryCredentialRepository()
        self.auth_token_repo = InMemoryTokenRepository()
        self.user_repo = InMemoryUserRepository()
        self.movie_repo = InMemoryMovieRepository()
        self.search_repo = InMemorySearchIndexRepository()
        self.notif_repo = InMemoryNotificationRepository()
        self.notif_dispatch = DummyNotificationDispatch()
        self.review_repo = InMemoryReviewRepository()
        self.rating_repo = InMemoryRatingRepository()
        self.col_repo = InMemoryCollectionRepository()

        # 3. Event Publishers
        self.user_publisher = UserEventPublisher(self.event_bus)
        self.movie_publisher = MovieEventPublisher(self.event_bus)

        # 4. Command/Query Services
        self.user_cmd_svc = UserCommandService(self.user_repo, self.user_publisher)
        self.movie_cmd_svc = MovieCommandService(self.movie_repo, self.movie_publisher)
        self.movie_query_svc = MovieQueryService(self.movie_repo)
        self.search_query_svc = SearchQueryService(self.search_repo)
        self.notif_cmd_svc = NotificationCommandService(self.notif_repo, self.notif_dispatch)

        # 5. Event Handlers
        self.auth_handler = AuthEventHandler(self.auth_cred_repo)
        self.search_handler = SearchIndexEventHandler(self.search_repo)
        self.notif_handler = NotificationEventHandler(self.notif_cmd_svc)

        # 6. Wiring Subscriptions
        self.event_bus.subscribe("UserCreated", self.auth_handler.create_credential_for_user)
        self.event_bus.subscribe("UserCreated", self.notif_handler.handle_user_created_notification)
        
        self.event_bus.subscribe("MovieCreated", self.search_handler.handle_movie_created)
        self.event_bus.subscribe("MovieUpdated", self.search_handler.handle_movie_updated)
        self.event_bus.subscribe("MovieDeleted", self.search_handler.handle_movie_deleted)

    async def run_end_to_end_test(self):
        print("=== Starting E2E Flow Test ===")
        
        # Flow 1: Create User -> Event -> Create Credential & Notification
        print("1. Creating User 'alice@example.com'...")
        user = await self.user_cmd_svc.register_user(RegisterUserCommand(email="alice@example.com", username="Alice"))
        
        cred = await self.auth_cred_repo.get_by_user_id(user.user_id)
        print(f" -> Auth Service Auto-created Credential? {'YES' if cred else 'NO'} (Role: {cred.role if cred else 'N/A'})")

        # Flow 2: Create Movie -> Event -> Search Indexing
        print("\n2. Creating Movie 'Inception'...")
        movie = await self.movie_cmd_svc.create_movie(CreateMovieCommand(
            title="Inception", description="Dream within a dream", release_year=2010
        ))
        
        docs = await self.search_query_svc.search_movies_by_keyword(SearchMoviesByKeywordQuery("Dream"))
        print(f" -> Search Service Auto-indexed Movie? {'YES' if docs else 'NO'} (Found title: {docs[0].title if docs else 'N/A'})")
        
        print("\n=== E2E Flow Test Completed Successfully! ===")

if __name__ == "__main__":
    bootstrap = SystemBootstrap()
    asyncio.run(bootstrap.run_end_to_end_test())
