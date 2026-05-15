from dataclasses import dataclass
from typing import Optional, List
from app.domain.review_entities import ModerationStatus

# Commands
@dataclass
class CreateReviewCommand:
    movie_id: str
    author_id: str
    content: str

@dataclass
class UpdateReviewCommand:
    review_id: str
    author_id: str
    content: str

@dataclass
class DeleteReviewCommand:
    review_id: str
    author_id: str

@dataclass
class HideReviewByAdminCommand:
    review_id: str
    admin_id: str

@dataclass
class CreateOrUpdateRatingCommand:
    movie_id: str
    author_id: str
    score: float

@dataclass
class DeleteRatingCommand:
    movie_id: str
    author_id: str

# Queries
@dataclass
class GetReviewsByMovieQuery:
    movie_id: str
    include_hidden: bool = False

@dataclass
class GetMyReviewsQuery:
    author_id: str

@dataclass
class GetReviewDetailQuery:
    review_id: str

@dataclass
class GetRatingSummaryByMovieQuery:
    movie_id: str

@dataclass
class GetMyRatingForMovieQuery:
    movie_id: str
    author_id: str

@dataclass
class CheckReviewOwnershipQuery:
    review_id: str
    requester_id: str

# Views
@dataclass
class ReviewView:
    review_id: str
    movie_id: str
    author_id: str
    content: str
    status: ModerationStatus

@dataclass
class RatingSummaryView:
    movie_id: str
    average_score: float
    rating_count: int

@dataclass
class OwnershipResult:
    is_owner: bool
