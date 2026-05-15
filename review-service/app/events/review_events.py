import uuid
from datetime import datetime
from shared.contracts.event_envelope import EventEnvelope
from shared.ports.event_publisher_port import EventPublisherPort

class ReviewEventPublisher:
    def __init__(self, publisher_port: EventPublisherPort):
        self.publisher_port = publisher_port

    def _create_envelope(self, event_type: str, payload: dict) -> EventEnvelope:
        return EventEnvelope(
            event_id=str(uuid.uuid4()),
            event_type=event_type,
            occurred_at=datetime.utcnow(),
            source="review-service",
            payload=payload
        )

    async def publish_review_created_event(self, payload: dict) -> None:
        await self.publisher_port.publish_event(self._create_envelope("ReviewCreated", payload))

    async def publish_review_deleted_event(self, payload: dict) -> None:
        await self.publisher_port.publish_event(self._create_envelope("ReviewDeleted", payload))

    async def publish_rating_updated_event(self, payload: dict) -> None:
        await self.publisher_port.publish_event(self._create_envelope("RatingUpdated", payload))
