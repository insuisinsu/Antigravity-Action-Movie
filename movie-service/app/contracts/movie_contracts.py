from dataclasses import dataclass, field
from typing import List, Optional

from app.domain.movie_entities import MovieStatus, CastMember


# Commands
@dataclass
class CreateMovieCommand:
    title: str
    description: str
    release_year: int
    external_id: Optional[str] = None
    cast: List[CastMember] = field(default_factory=list)

@dataclass
class UpdateMovieCommand:
    movie_id: str
    title: Optional[str] = None
    description: Optional[str] = None
    release_year: Optional[int] = None

@dataclass
class DeactivateMovieCommand:
    movie_id: str

@dataclass
class UpdateMovieCastCommand:
    movie_id: str
    cast: List[CastMember]

@dataclass
class ImportMovieCommand:
    external_id: str


# Queries
@dataclass
class GetMovieListQuery:
    limit: int = 10
    offset: int = 0

@dataclass
class GetMovieDetailQuery:
    movie_id: str

@dataclass
class CheckMovieExistsQuery:
    movie_id: str

@dataclass
class GetMovieSummaryQuery:
    movie_id: str

@dataclass
class FindMovieByExternalIdQuery:
    external_id: str


# Views / Results
@dataclass
class MovieView:
    movie_id: str
    title: str
    description: str
    release_year: int
    status: MovieStatus
    external_id: Optional[str] = None
    cast: List[dict] = field(default_factory=list)

@dataclass
class MovieSummaryView:
    movie_id: str
    title: str
    release_year: int

@dataclass
class MovieExistsResult:
    exists: bool

@dataclass
class ExternalMovieMetadata:
    external_id: str
    title: str
    description: str
    release_year: int
    cast: List[CastMember]
