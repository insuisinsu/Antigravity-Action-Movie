from typing import Protocol


class MovieValidationPort(Protocol):
    async def verify_movie_exists_for_review(self, query: object) -> object:
        """
        Validates whether a referenced movie can be used as the target of a review or rating.

        The Review Service depends on this port instead of directly reading Movie Service
        storage or re-implementing movie catalog logic.

        Responsibilities:
        - Submit movie existence validation to the external movie boundary.
        - Return a result that review and rating command services can enforce.

        Non-responsibilities:
        - This port does not return full movie details.
        - This port does not persist review or rating records.
        """
        ...
