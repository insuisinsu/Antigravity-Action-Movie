from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class CollectionItem:
    movie_id: str
    added_at: str

@dataclass
class Collection:
    collection_id: str
    owner_id: str
    title: str
    description: str
    is_public: bool = False
    items: List[CollectionItem] = field(default_factory=list)
