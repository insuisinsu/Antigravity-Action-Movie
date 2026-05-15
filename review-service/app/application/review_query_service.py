from typing import List, Optional
from app.contracts.review_contracts import (
    GetReviewsByMovieQuery, GetMyReviewsQuery, GetReviewDetailQuery,
    GetRatingSummaryByMovieQuery, GetMyRatingForMovieQuery, CheckReviewOwnershipQuery,
    ReviewView, RatingSummaryView, OwnershipResult
)
from app.ports.review_ports import ReviewRepositoryPort, RatingRepositoryPort
from app.domain.review_entities import ModerationStatus

class ReviewQueryService:
    def __init__(self, review_repo: ReviewRepositoryPort, rating_repo: RatingRepositoryPort):
        self.review_repo = review_repo
        self.rating_repo = rating_repo

    async def get_reviews_by_movie(self, query: GetReviewsByMovieQuery) -> List[ReviewView]:
        reviews = await self.review_repo.get_by_movie_id(query.movie_id)
        return [
            ReviewView(
                review_id=r.review_id,
                movie_id=r.movie_id,
                author_id=r.author_id,
                content=r.content,
                status=r.status
            ) for r in reviews if query.include_hidden or r.status == ModerationStatus.APPROVED
        ]

    async def get_my_reviews(self, query: GetMyReviewsQuery) -> List[ReviewView]:
        reviews = await self.review_repo.get_by_author_id(query.author_id)
        return [
            ReviewView(
                review_id=r.review_id,
                movie_id=r.movie_id,
                author_id=r.author_id,
                content=r.content,
                status=r.status
            ) for r in reviews
        ]

    async def get_review_detail(self, query: GetReviewDetailQuery) -> Optional[ReviewView]:
        r = await self.review_repo.get_by_id(query.review_id)
        if not r: return None
        return ReviewView(
            review_id=r.review_id, movie_id=r.movie_id,
            author_id=r.author_id, content=r.content, status=r.status
        )

    async def get_rating_summary_by_movie(self, query: GetRatingSummaryByMovieQuery) -> RatingSummaryView:
        ratings = await self.rating_repo.get_by_movie_id(query.movie_id)
        count = len(ratings)
        avg = sum(r.score for r in ratings) / count if count > 0 else 0.0
        return RatingSummaryView(movie_id=query.movie_id, average_score=avg, rating_count=count)

    async def get_my_rating_for_movie(self, query: GetMyRatingForMovieQuery) -> Optional[float]:
        r = await self.rating_repo.get_by_movie_and_author(query.movie_id, query.author_id)
        return r.score if r else None

    async def check_review_ownership(self, query: CheckReviewOwnershipQuery) -> OwnershipResult:
        r = await self.review_repo.get_by_id(query.review_id)
        if not r: return OwnershipResult(is_owner=False)
        return OwnershipResult(is_owner=(r.author_id == query.requester_id))
