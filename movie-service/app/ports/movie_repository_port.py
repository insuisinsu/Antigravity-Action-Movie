from typing import Protocol, Optional, List
from app.domain.movie_entities import Movie

class MovieRepositoryPort(Protocol):
    async def save(self, movie: Movie) -> None:
        """Persists a movie entity."""
        ...

    async def get_by_id(self, movie_id: str) -> Optional[Movie]:
        """Retrieves a movie by its identifier."""
        ...

    async def list_active_movies(self, limit: int, offset: int) -> List[Movie]:
        """Retrieves a paginated list of active movies."""
        ...

    async def exists_by_title(self, title: str) -> bool:
        """Checks if a movie with the exact title already exists."""
        ...

    async def find_by_external_id(self, external_id: str) -> Optional[Movie]:
        """Finds a movie by its external provider identifier."""
        ...
