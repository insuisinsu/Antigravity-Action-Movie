from typing import Protocol
from shared.contracts.event_envelope import EventEnvelope


class EventPublisherPort(Protocol):
    async def publish_event(self, event: EventEnvelope[object]) -> None:
        """
        Publishes a domain or integration event to the configured message broker.

        The application layer depends on this abstraction rather than directly
        depending on Kafka, RabbitMQ, or any specific messaging technology.

        Responsibilities:
        - Accept a fully prepared event envelope from the application layer.
        - Deliver the event to the infrastructure-specific publisher adapter.
        - Preserve application-level decoupling from broker implementation details.

        Non-responsibilities:
        - This port does not decide whether an event should be emitted.
        - This port does not construct event payloads.
        - This port does not implement retry, persistence, or outbox logic directly.
        """
        ...
