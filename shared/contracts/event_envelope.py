from dataclasses import dataclass
from datetime import datetime
from typing import Generic, TypeVar


T = TypeVar("T")


@dataclass(frozen=True)
class EventEnvelope(Generic[T]):
    """
    Defines the canonical envelope for domain and integration events.

    Every event exchanged through the message broker should be wrapped by this
    envelope so that consumers can process events consistently regardless of
    their producing service.

    Responsibilities:
    - Standardize event identity and event type information.
    - Record the time at which the event was produced.
    - Identify the source service that emitted the event.
    - Carry the event-specific payload in a transport-neutral format.

    Non-responsibilities:
    - This contract does not persist event messages.
    - This contract does not guarantee delivery semantics.
    - This contract does not define broker-specific serialization details.
    """

    event_id: str
    event_type: str
    occurred_at: datetime
    source: str
    payload: T
