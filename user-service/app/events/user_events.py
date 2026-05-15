import uuid
from datetime import datetime
from typing import Any
from shared.contracts.event_envelope import EventEnvelope
from shared.ports.event_publisher_port import EventPublisherPort

class UserEventPublisher:
    def __init__(self, publisher_port: EventPublisherPort):
        self.publisher_port = publisher_port

    def _create_envelope(self, event_type: str, payload: Any) -> EventEnvelope:
        return EventEnvelope(
            event_id=str(uuid.uuid4()),
            event_type=event_type,
            occurred_at=datetime.utcnow(),
            source="user-service",
            payload=payload
        )

    async def publish_user_created_event(self, payload: dict) -> None:
        event = self._create_envelope("UserCreated", payload)
        await self.publisher_port.publish_event(event)

    async def publish_user_updated_event(self, payload: dict) -> None:
        event = self._create_envelope("UserUpdated", payload)
        await self.publisher_port.publish_event(event)

    async def publish_user_deactivated_event(self, payload: dict) -> None:
        event = self._create_envelope("UserDeactivated", payload)
        await self.publisher_port.publish_event(event)
