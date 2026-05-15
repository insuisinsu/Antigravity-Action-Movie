import pytest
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
