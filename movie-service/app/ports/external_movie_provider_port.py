from dataclasses import dataclass
from typing import Protocol, Optional
from app.contracts.movie_contracts import ExternalMovieMetadata

class ExternalMovieProviderPort(Protocol):
    async def fetch_movie_metadata(self, external_id: str) -> Optional[ExternalMovieMetadata]:
        """
        Retrieves raw or normalized movie metadata from an external movie information source.

        The Movie Service import workflow depends on this abstraction rather than coupling
        directly to a vendor-specific API client.
        """
        ...
