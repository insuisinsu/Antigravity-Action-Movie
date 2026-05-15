from shared.contracts.event_envelope import EventEnvelope
from app.ports.search_ports import SearchIndexRepositoryPort
from app.domain.search_entities import MovieSearchDocument, SearchCastMember

class SearchIndexEventHandler:
    def __init__(self, repo: SearchIndexRepositoryPort):
        self.repo = repo

    async def handle_movie_created(self, event: EventEnvelope) -> None:
        payload = event.payload
        doc = MovieSearchDocument(
            movie_id=payload["movie_id"],
            title=payload["title"],
            description=payload.get("description", ""),
            release_year=payload["release_year"],
            cast=[SearchCastMember(name=c["name"], role=c["role"]) for c in payload.get("cast", [])]
        )
        await self.repo.save_document(doc)

    async def handle_movie_updated(self, event: EventEnvelope) -> None:
        payload = event.payload
        doc = await self.repo.get_document(payload["movie_id"])
        if doc:
            if "title" in payload: doc.title = payload["title"]
            if "description" in payload: doc.description = payload["description"]
            if "release_year" in payload: doc.release_year = payload["release_year"]
            if "cast" in payload: 
                doc.cast = [SearchCastMember(name=c["name"], role=c["role"]) for c in payload["cast"]]
            await self.repo.save_document(doc)

    async def handle_movie_deleted(self, event: EventEnvelope) -> None:
        payload = event.payload
        doc = await self.repo.get_document(payload["movie_id"])
        if doc:
            doc.is_active = False
            await self.repo.save_document(doc)

    async def handle_review_created(self, event: EventEnvelope) -> None:
        payload = event.payload
        doc = await self.repo.get_document(payload["movie_id"])
        if doc:
            doc.review_count += 1
            await self.repo.save_document(doc)

    async def handle_review_deleted(self, event: EventEnvelope) -> None:
        payload = event.payload
        doc = await self.repo.get_document(payload["movie_id"])
        if doc:
            doc.review_count = max(0, doc.review_count - 1)
            await self.repo.save_document(doc)

    async def handle_rating_updated(self, event: EventEnvelope) -> None:
        # Note: the payload needs average score to perfectly sync, but for simplicity
        # we can assume this handler somehow fetches the exact average if we had a MovieValidationPort.
        # Here we just take the score from payload as absolute or do a dummy calculation.
        pass
        
    async def rebuild_movie_search_document(self, command: object) -> object:
        pass
