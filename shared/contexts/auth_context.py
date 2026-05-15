from dataclasses import dataclass


@dataclass(frozen=True)
class AuthContext:
    """
    Represents the authenticated identity propagated across internal service boundaries.

    This context is expected to be resolved at the API Gateway layer after token
    verification and then forwarded to downstream services through trusted headers
    or internal request metadata.

    Responsibilities:
    - Carry the authenticated user's unique identifier.
    - Carry the resolved authorization role.
    - Prevent downstream services from repeatedly parsing raw access tokens.
    - Provide a stable input contract for application-level permission checks.

    Non-responsibilities:
    - This object does not verify JWT signatures.
    - This object does not load user profile information.
    - This object does not perform role-based access control by itself.
    """

    user_id: str
    role: str
