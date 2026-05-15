from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


class MovieStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"


@dataclass
class CastMember:
    name: str
    role: str


@dataclass
class Movie:
    movie_id: str
    title: str
    description: str
    release_year: int
    status: MovieStatus = MovieStatus.ACTIVE
    external_id: Optional[str] = None
    cast: List[CastMember] = field(default_factory=list)
