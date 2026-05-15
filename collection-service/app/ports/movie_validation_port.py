from typing import Protocol


class MovieValidationPort(Protocol):
    async def verify_movie_exists_for_collection(self, query: object) -> object:
        """
        Validates that a movie identifier is acceptable for collection membership.

        This port abstracts the synchronous dependency from Collection Service to
        Movie Service. The Collection application layer depends only on this contract,
        not on a concrete HTTP client or remote transport implementation.

        Responsibilities:
        - Submit a movie existence query to the external movie boundary.
        - Return a normalized existence decision usable by collection command logic.

        Non-responsibilities:
        - This port does not load full movie detail views.
        - This port does not persist collection data.
        """
        ...
