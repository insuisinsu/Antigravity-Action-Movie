from dataclasses import dataclass
from typing import Optional

# Queries
@dataclass
class SearchMoviesByKeywordQuery:
    keyword: str
    limit: int = 10
    offset: int = 0

@dataclass
class FilterMoviesByGenreQuery:
    genre: str

@dataclass
class FilterMoviesByActorQuery:
    actor_name: str

@dataclass
class FilterMoviesByDirectorQuery:
    director_name: str

@dataclass
class FilterMoviesByReleaseYearQuery:
    year: int

@dataclass
class FilterMoviesByMinimumRatingQuery:
    min_rating: float

@dataclass
class SearchMoviesCompositeFilterQuery:
    keyword: Optional[str] = None
    min_rating: Optional[float] = None
    actor_name: Optional[str] = None
    limit: int = 10
    offset: int = 0

@dataclass
class GetSearchIndexHealthQuery:
    pass

# Views
@dataclass
class MovieSearchResultView:
    movie_id: str
    title: str
    release_year: int
    average_rating: float

@dataclass
class SearchHealthView:
    status: str
    document_count: int
