from typing import Protocol, List, Optional
from app.domain.search_entities import MovieSearchDocument

class SearchIndexRepositoryPort(Protocol):
    async def save_document(self, doc: MovieSearchDocument) -> None: ...
    async def get_document(self, movie_id: str) -> Optional[MovieSearchDocument]: ...
    async def search(self, keyword: Optional[str]=None, min_rating: Optional[float]=None, actor_name: Optional[str]=None, limit: int=10, offset: int=0) -> List[MovieSearchDocument]: ...
    async def get_document_count(self) -> int: ...

class InMemorySearchIndexRepository(SearchIndexRepositoryPort):
    def __init__(self):
        self.docs = {}

    async def save_document(self, doc: MovieSearchDocument) -> None:
        self.docs[doc.movie_id] = doc

    async def get_document(self, movie_id: str) -> Optional[MovieSearchDocument]:
        return self.docs.get(movie_id)

    async def search(self, keyword: Optional[str]=None, min_rating: Optional[float]=None, actor_name: Optional[str]=None, limit: int=10, offset: int=0) -> List[MovieSearchDocument]:
        results = []
        for doc in self.docs.values():
            if not doc.is_active: continue
            
            if keyword and keyword.lower() not in doc.title.lower() and keyword.lower() not in doc.description.lower():
                continue
            if min_rating and doc.average_rating < min_rating:
                continue
            if actor_name and not any(actor_name.lower() in c.name.lower() for c in doc.cast):
                continue
            
            results.append(doc)
            
        return results[offset : offset + limit]

    async def get_document_count(self) -> int:
        return len(self.docs)
