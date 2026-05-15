from dataclasses import dataclass
from typing import List, Optional

# Commands
@dataclass
class CreateCollectionCommand:
    owner_id: str
    title: str
    description: str
    is_public: bool = False

@dataclass
class UpdateCollectionCommand:
    collection_id: str
    owner_id: str
    title: Optional[str] = None
    description: Optional[str] = None
    is_public: Optional[bool] = None

@dataclass
class DeleteCollectionCommand:
    collection_id: str
    owner_id: str

@dataclass
class AddMovieToCollectionCommand:
    collection_id: str
    owner_id: str
    movie_id: str

@dataclass
class RemoveMovieFromCollectionCommand:
    collection_id: str
    owner_id: str
    movie_id: str

# Queries
@dataclass
class GetMyCollectionsQuery:
    owner_id: str

@dataclass
class GetCollectionDetailQuery:
    collection_id: str
    requester_id: Optional[str] = None

@dataclass
class GetCollectionItemsQuery:
    collection_id: str
    requester_id: Optional[str] = None

@dataclass
class CheckCollectionOwnershipQuery:
    collection_id: str
    requester_id: str

@dataclass
class CheckMovieAlreadyAddedQuery:
    collection_id: str
    movie_id: str

# Views
@dataclass
class CollectionView:
    collection_id: str
    owner_id: str
    title: str
    description: str
    is_public: bool
    item_count: int

@dataclass
class OwnershipResult:
    is_owner: bool

@dataclass
class AlreadyAddedResult:
    already_added: bool
