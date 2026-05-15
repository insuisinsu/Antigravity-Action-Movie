from dataclasses import dataclass
from enum import Enum

class ModerationStatus(str, Enum):
    APPROVED = "APPROVED"
    HIDDEN = "HIDDEN"
    PENDING = "PENDING"

@dataclass
class Review:
    review_id: str
    movie_id: str
    author_id: str
    content: str
    status: ModerationStatus = ModerationStatus.APPROVED

@dataclass
class Rating:
    rating_id: str
    movie_id: str
    author_id: str
    score: float
