from typing import Optional, List
from app.domain.movie_entities import Movie, MovieStatus
from app.ports.movie_repository_port import MovieRepositoryPort

class InMemoryMovieRepository(MovieRepositoryPort):
    def __init__(self):
        self.movies = {}  # dict mapping movie_id to Movie

    async def save(self, movie: Movie) -> None:
        self.movies[movie.movie_id] = movie

    async def get_by_id(self, movie_id: str) -> Optional[Movie]:
        return self.movies.get(movie_id)

    async def list_active_movies(self, limit: int, offset: int) -> List[Movie]:
        active_movies = [m for m in self.movies.values() if m.status == MovieStatus.ACTIVE]
        return active_movies[offset : offset + limit]

    async def exists_by_title(self, title: str) -> bool:
        return any(m.title == title for m in self.movies.values())

    async def find_by_external_id(self, external_id: str) -> Optional[Movie]:
        for movie in self.movies.values():
            if movie.external_id == external_id:
                return movie
        return None
