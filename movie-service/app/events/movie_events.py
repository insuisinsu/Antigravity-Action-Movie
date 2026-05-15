from datetime import datetime
from typing import Any
import uuid

from shared.contracts.event_envelope import EventEnvelope
from shared.ports.event_publisher_port import EventPublisherPort

class MovieEventPublisher:
    def __init__(self, publisher_port: EventPublisherPort):
        self.publisher_port = publisher_port

    def _create_envelope(self, event_type: str, payload: Any) -> EventEnvelope:
        return EventEnvelope(
            event_id=str(uuid.uuid4()),
            event_type=event_type,
            occurred_at=datetime.utcnow(),
            source="movie-service",
            payload=payload
        )

    async def publish_movie_created_event(self, payload: dict) -> None:
        """
        Publishes the MovieCreated event after successful movie creation.
        """
        event = self._create_envelope("MovieCreated", payload)
        await self.publisher_port.publish_event(event)

    async def publish_movie_updated_event(self, payload: dict) -> None:
        """
        Publishes the MovieUpdated event after authoritative movie metadata changes.
        """
        event = self._create_envelope("MovieUpdated", payload)
        await self.publisher_port.publish_event(event)

    async def publish_movie_deleted_event(self, payload: dict) -> None:
        """
        Publishes the MovieDeleted event after movie deactivation or deletion semantics
        are applied in Movie Service.
        """
        event = self._create_envelope("MovieDeleted", payload)
        await self.publisher_port.publish_event(event)
