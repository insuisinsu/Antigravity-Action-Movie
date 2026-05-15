from typing import Protocol, Optional, List
from app.domain.review_entities import Review, Rating

class ReviewRepositoryPort(Protocol):
    async def save(self, review: Review) -> None: ...
    async def get_by_id(self, review_id: str) -> Optional[Review]: ...
    async def get_by_movie_id(self, movie_id: str) -> List[Review]: ...
    async def get_by_author_id(self, author_id: str) -> List[Review]: ...
    async def delete(self, review_id: str) -> None: ...

class RatingRepositoryPort(Protocol):
    async def save(self, rating: Rating) -> None: ...
    async def get_by_movie_and_author(self, movie_id: str, author_id: str) -> Optional[Rating]: ...
    async def get_by_movie_id(self, movie_id: str) -> List[Rating]: ...
    async def delete(self, rating_id: str) -> None: ...

class MovieValidationPort(Protocol):
    async def verify_movie_exists_for_review(self, movie_id: str) -> bool: ...

class InMemoryReviewRepository(ReviewRepositoryPort):
    def __init__(self): self.reviews = {}
    async def save(self, r: Review): self.reviews[r.review_id] = r
    async def get_by_id(self, r_id: str): return self.reviews.get(r_id)
    async def get_by_movie_id(self, m_id: str): return [r for r in self.reviews.values() if r.movie_id == m_id]
    async def get_by_author_id(self, a_id: str): return [r for r in self.reviews.values() if r.author_id == a_id]
    async def delete(self, r_id: str): 
        if r_id in self.reviews: del self.reviews[r_id]

class InMemoryRatingRepository(RatingRepositoryPort):
    def __init__(self): self.ratings = {}
    async def save(self, r: Rating): self.ratings[r.rating_id] = r
    async def get_by_movie_and_author(self, m_id: str, a_id: str):
        for r in self.ratings.values():
            if r.movie_id == m_id and r.author_id == a_id: return r
        return None
    async def get_by_movie_id(self, m_id: str): return [r for r in self.ratings.values() if r.movie_id == m_id]
    async def delete(self, r_id: str):
        if r_id in self.ratings: del self.ratings[r_id]
