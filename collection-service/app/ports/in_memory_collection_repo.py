from typing import Optional, List
from app.domain.collection_entities import Collection
from app.ports.collection_ports import CollectionRepositoryPort

class InMemoryCollectionRepository(CollectionRepositoryPort):
    def __init__(self):
        self.collections = {}

    async def save(self, collection: Collection) -> None:
        self.collections[collection.collection_id] = collection

    async def get_by_id(self, collection_id: str) -> Optional[Collection]:
        return self.collections.get(collection_id)

    async def get_by_owner_id(self, owner_id: str) -> List[Collection]:
        return [c for c in self.collections.values() if c.owner_id == owner_id]

    async def delete(self, collection_id: str) -> None:
        if collection_id in self.collections:
            del self.collections[collection_id]
