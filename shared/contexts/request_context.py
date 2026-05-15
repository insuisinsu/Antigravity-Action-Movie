from dataclasses import dataclass


@dataclass(frozen=True)
class RequestContext:
    """
    Describes the request-level execution context shared across services.

    The context is used for observability, traceability, and consistent logging.
    It should be created at the edge of the system and propagated through every
    synchronous service call whenever possible.

    Responsibilities:
    - Carry a request identifier for distributed tracing.
    - Carry the originating client correlation identifier when available.
    - Provide a common metadata object for structured logs and error responses.

    Non-responsibilities:
    - This object does not contain business payload data.
    - This object does not perform tracing or logging by itself.
    """

    request_id: str
    correlation_id: str | None = None
