from typing import Protocol, Optional, List
from app.domain.collection_entities import Collection

class CollectionRepositoryPort(Protocol):
    async def save(self, collection: Collection) -> None:
        ...

    async def get_by_id(self, collection_id: str) -> Optional[Collection]:
        ...

    async def get_by_owner_id(self, owner_id: str) -> List[Collection]:
        ...

    async def delete(self, collection_id: str) -> None:
        ...

class MovieValidationPort(Protocol):
    async def verify_movie_exists_for_collection(self, movie_id: str) -> bool:
        """
        Validates that a movie identifier is acceptable for collection membership.
        """
        ...
