from typing import List, Optional
from app.contracts.collection_contracts import (
    GetMyCollectionsQuery, GetCollectionDetailQuery, GetCollectionItemsQuery,
    CheckCollectionOwnershipQuery, CheckMovieAlreadyAddedQuery,
    CollectionView, OwnershipResult, AlreadyAddedResult
)
from app.ports.collection_ports import CollectionRepositoryPort

class CollectionQueryService:
    def __init__(self, repository: CollectionRepositoryPort):
        self.repository = repository

    async def get_my_collections(self, query: GetMyCollectionsQuery) -> List[CollectionView]:
        collections = await self.repository.get_by_owner_id(query.owner_id)
        return [
            CollectionView(
                collection_id=c.collection_id,
                owner_id=c.owner_id,
                title=c.title,
                description=c.description,
                is_public=c.is_public,
                item_count=len(c.items)
            ) for c in collections
        ]

    async def get_collection_detail(self, query: GetCollectionDetailQuery) -> Optional[CollectionView]:
        c = await self.repository.get_by_id(query.collection_id)
        if not c: return None
        if not c.is_public and c.owner_id != query.requester_id:
            return None # Unauthorized
        return CollectionView(
            collection_id=c.collection_id,
            owner_id=c.owner_id,
            title=c.title,
            description=c.description,
            is_public=c.is_public,
            item_count=len(c.items)
        )

    async def get_collection_items(self, query: GetCollectionItemsQuery) -> List[dict]:
        c = await self.repository.get_by_id(query.collection_id)
        if not c: return []
        if not c.is_public and c.owner_id != query.requester_id:
            return [] # Unauthorized
        return [{"movie_id": item.movie_id, "added_at": item.added_at} for item in c.items]

    async def check_collection_ownership(self, query: CheckCollectionOwnershipQuery) -> OwnershipResult:
        c = await self.repository.get_by_id(query.collection_id)
        if not c: return OwnershipResult(is_owner=False)
        return OwnershipResult(is_owner=(c.owner_id == query.requester_id))

    async def check_movie_already_added(self, query: CheckMovieAlreadyAddedQuery) -> AlreadyAddedResult:
        c = await self.repository.get_by_id(query.collection_id)
        if not c: return AlreadyAddedResult(already_added=False)
        return AlreadyAddedResult(already_added=any(item.movie_id == query.movie_id for item in c.items))
