import pytest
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
