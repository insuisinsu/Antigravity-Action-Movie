from typing import List
from app.contracts.search_contracts import (
    SearchMoviesByKeywordQuery, FilterMoviesByGenreQuery,
    FilterMoviesByActorQuery, FilterMoviesByDirectorQuery,
    FilterMoviesByReleaseYearQuery, FilterMoviesByMinimumRatingQuery,
    SearchMoviesCompositeFilterQuery, GetSearchIndexHealthQuery,
    MovieSearchResultView, SearchHealthView
)
from app.ports.search_ports import SearchIndexRepositoryPort

class SearchQueryService:
    def __init__(self, repo: SearchIndexRepositoryPort):
        self.repo = repo

    async def search_movies_by_keyword(self, query: SearchMoviesByKeywordQuery) -> List[MovieSearchResultView]:
        docs = await self.repo.search(keyword=query.keyword, limit=query.limit, offset=query.offset)
        return [MovieSearchResultView(d.movie_id, d.title, d.release_year, d.average_rating) for d in docs]

    async def filter_movies_by_genre(self, query: FilterMoviesByGenreQuery) -> List[MovieSearchResultView]:
        # simplified 
        return []

    async def filter_movies_by_actor(self, query: FilterMoviesByActorQuery) -> List[MovieSearchResultView]:
        docs = await self.repo.search(actor_name=query.actor_name)
        return [MovieSearchResultView(d.movie_id, d.title, d.release_year, d.average_rating) for d in docs]

    async def filter_movies_by_director(self, query: FilterMoviesByDirectorQuery) -> List[MovieSearchResultView]:
        return []

    async def filter_movies_by_release_year(self, query: FilterMoviesByReleaseYearQuery) -> List[MovieSearchResultView]:
        return []

    async def filter_movies_by_minimum_rating(self, query: FilterMoviesByMinimumRatingQuery) -> List[MovieSearchResultView]:
        docs = await self.repo.search(min_rating=query.min_rating)
        return [MovieSearchResultView(d.movie_id, d.title, d.release_year, d.average_rating) for d in docs]

    async def search_movies_with_composite_filter(self, query: SearchMoviesCompositeFilterQuery) -> List[MovieSearchResultView]:
        docs = await self.repo.search(
            keyword=query.keyword, min_rating=query.min_rating, actor_name=query.actor_name,
            limit=query.limit, offset=query.offset
        )
        return [MovieSearchResultView(d.movie_id, d.title, d.release_year, d.average_rating) for d in docs]

    async def get_search_index_health(self, query: GetSearchIndexHealthQuery) -> SearchHealthView:
        count = await self.repo.get_document_count()
        return SearchHealthView(status="HEALTHY", document_count=count)
