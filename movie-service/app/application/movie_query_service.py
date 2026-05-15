from typing import List, Optional
from app.contracts.movie_contracts import (
    GetMovieListQuery, GetMovieDetailQuery, CheckMovieExistsQuery, GetMovieSummaryQuery,
    FindMovieByExternalIdQuery, MovieView, MovieSummaryView, MovieExistsResult
)
from app.ports.movie_repository_port import MovieRepositoryPort

class MovieQueryService:
    def __init__(self, repository: MovieRepositoryPort):
        self.repository = repository

    async def get_movie_list(self, query: GetMovieListQuery) -> List[MovieView]:
        """
        Retrieves a paginated list of movie catalog entries.
        """
        movies = await self.repository.list_active_movies(limit=query.limit, offset=query.offset)
        return [
            MovieView(
                movie_id=m.movie_id,
                title=m.title,
                description=m.description,
                release_year=m.release_year,
                status=m.status,
                external_id=m.external_id,
                cast=[{"name": c.name, "role": c.role} for c in m.cast]
            ) for m in movies
        ]

    async def get_movie_detail(self, query: GetMovieDetailQuery) -> Optional[MovieView]:
        """
        Retrieves detailed metadata for a single movie catalog item.
        """
        m = await self.repository.get_by_id(query.movie_id)
        if not m:
            return None
            
        return MovieView(
            movie_id=m.movie_id,
            title=m.title,
            description=m.description,
            release_year=m.release_year,
            status=m.status,
            external_id=m.external_id,
            cast=[{"name": c.name, "role": c.role} for c in m.cast]
        )

    async def check_movie_exists(self, query: CheckMovieExistsQuery) -> MovieExistsResult:
        """
        Confirms whether a movie exists and is available for cross-service referencing.
        """
        movie = await self.repository.get_by_id(query.movie_id)
        return MovieExistsResult(exists=movie is not None)

    async def get_movie_summary(self, query: GetMovieSummaryQuery) -> Optional[MovieSummaryView]:
        """
        Returns a lightweight movie summary view for composition-oriented read scenarios.
        """
        movie = await self.repository.get_by_id(query.movie_id)
        if not movie:
            return None
        return MovieSummaryView(
            movie_id=movie.movie_id,
            title=movie.title,
            release_year=movie.release_year
        )

    async def find_movie_by_external_id(self, query: FindMovieByExternalIdQuery) -> MovieExistsResult:
        """
        Finds whether an external provider identifier is already mapped to a movie record.
        """
        movie = await self.repository.find_by_external_id(query.external_id)
        return MovieExistsResult(exists=movie is not None)
