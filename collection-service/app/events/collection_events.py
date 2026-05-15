import uuid
from datetime import datetime
from typing import Any
from shared.contracts.event_envelope import EventEnvelope
from shared.ports.event_publisher_port import EventPublisherPort

class CollectionEventPublisher:
    def __init__(self, publisher_port: EventPublisherPort):
        self.publisher_port = publisher_port

    def _create_envelope(self, event_type: str, payload: Any) -> EventEnvelope:
        return EventEnvelope(
            event_id=str(uuid.uuid4()),
            event_type=event_type,
            occurred_at=datetime.utcnow(),
            source="collection-service",
            payload=payload
        )

    async def publish_collection_created_event(self, payload: dict) -> None:
        await self.publisher_port.publish_event(self._create_envelope("CollectionCreated", payload))

    async def publish_collection_updated_event(self, payload: dict) -> None:
        await self.publisher_port.publish_event(self._create_envelope("CollectionUpdated", payload))

    async def publish_collection_deleted_event(self, payload: dict) -> None:
        await self.publisher_port.publish_event(self._create_envelope("CollectionDeleted", payload))

    async def publish_collection_item_added_event(self, payload: dict) -> None:
        await self.publisher_port.publish_event(self._create_envelope("CollectionItemAdded", payload))

    async def publish_collection_item_removed_event(self, payload: dict) -> None:
        await self.publisher_port.publish_event(self._create_envelope("CollectionItemRemoved", payload))
