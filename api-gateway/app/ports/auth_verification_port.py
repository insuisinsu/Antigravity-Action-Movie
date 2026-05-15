from typing import Protocol


class AuthVerificationPort(Protocol):
    async def verify_access_token_for_gateway(self, query: object) -> object:
        """
        Delegates access-token verification to the Auth Service.

        The API Gateway depends on this abstraction so that the transport mechanism
        used to contact Auth Service remains replaceable and testable.
        """
        ...

    async def resolve_user_role_for_gateway(self, query: object) -> object:
        """
        Retrieves the effective authorization role required for route-level policy checks.

        This abstraction prevents direct coupling between gateway authorization decisions
        and the Auth Service transport implementation.
        """
        ...
