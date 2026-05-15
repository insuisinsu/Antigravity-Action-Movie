from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class SearchCastMember:
    name: str
    role: str

@dataclass
class MovieSearchDocument:
    movie_id: str
    title: str
    description: str
    release_year: int
    cast: List[SearchCastMember] = field(default_factory=list)
    average_rating: float = 0.0
    review_count: int = 0
    is_active: bool = True
