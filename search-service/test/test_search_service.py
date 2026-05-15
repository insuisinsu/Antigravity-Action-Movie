import pytest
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
