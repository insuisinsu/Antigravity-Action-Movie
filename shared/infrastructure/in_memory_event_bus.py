import asyncio
from typing import Callable, Dict, List, Awaitable
from shared.contracts.event_envelope import EventEnvelope
from shared.ports.event_publisher_port import EventPublisherPort

class InMemoryEventBus(EventPublisherPort):
    def __init__(self):
        self.subscribers: Dict[str, List[Callable[[EventEnvelope], Awaitable[None]]]] = {}

    def subscribe(self, event_type: str, handler: Callable[[EventEnvelope], Awaitable[None]]):
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        self.subscribers[event_type].append(handler)

    async def publish_event(self, event: EventEnvelope) -> None:
        """
        Routes the event to all registered subscribers asynchronously.
        """
        handlers = self.subscribers.get(event.event_type, [])
        for handler in handlers:
            # We await them sequentially here for predictable testing, 
            # but in reality this could be asyncio.gather(*tasks)
            await handler(event)
