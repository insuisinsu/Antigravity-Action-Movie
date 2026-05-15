from app.contracts.movie_contracts import ImportMovieCommand, CreateMovieCommand
from app.ports.external_movie_provider_port import ExternalMovieProviderPort
from app.application.movie_command_service import MovieCommandService
from app.application.movie_query_service import MovieQueryService
from app.contracts.movie_contracts import FindMovieByExternalIdQuery

class MovieImportService:
    def __init__(
        self, 
        provider_port: ExternalMovieProviderPort,
        command_service: MovieCommandService,
        query_service: MovieQueryService
    ):
        self.provider_port = provider_port
        self.command_service = command_service
        self.query_service = query_service

    async def import_movie_from_external_source(self, command: ImportMovieCommand) -> object:
        """
        Imports a movie metadata candidate from an external movie information provider.
        """
        # 1. Check duplicate via external ID
        exists_result = await self.query_service.find_movie_by_external_id(
            FindMovieByExternalIdQuery(external_id=command.external_id)
        )
        if exists_result.exists:
            raise ValueError(f"Movie with external_id '{command.external_id}' already exists.")

        # 2. Fetch metadata from provider
        metadata = await self.provider_port.fetch_movie_metadata(command.external_id)
        if not metadata:
            raise ValueError(f"External movie provider returned no metadata for id '{command.external_id}'.")

        # 3. Formulate CreateCommand
        create_command = CreateMovieCommand(
            title=metadata.title,
            description=metadata.description,
            release_year=metadata.release_year,
            external_id=metadata.external_id,
            cast=metadata.cast
        )

        # 4. Create internal movie
        return await self.command_service.create_movie(create_command)
