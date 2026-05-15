import pytest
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
