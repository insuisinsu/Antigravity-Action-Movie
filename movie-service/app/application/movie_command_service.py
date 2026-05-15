import uuid
from app.contracts.movie_contracts import (
    CreateMovieCommand, UpdateMovieCommand, DeactivateMovieCommand, UpdateMovieCastCommand
)
from app.domain.movie_entities import Movie, MovieStatus
from app.ports.movie_repository_port import MovieRepositoryPort
from app.events.movie_events import MovieEventPublisher

class MovieCommandService:
    def __init__(self, repository: MovieRepositoryPort, event_publisher: MovieEventPublisher):
        self.repository = repository
        self.event_publisher = event_publisher

    async def create_movie(self, command: CreateMovieCommand) -> Movie:
        """
        Creates a new movie metadata record as the authoritative movie-domain entity.
        """
        if await self.repository.exists_by_title(command.title):
            raise ValueError(f"Movie with title '{command.title}' already exists.")

        movie = Movie(
            movie_id=str(uuid.uuid4()),
            title=command.title,
            description=command.description,
            release_year=command.release_year,
            external_id=command.external_id,
            cast=command.cast
        )

        await self.repository.save(movie)

        await self.event_publisher.publish_movie_created_event({
            "movie_id": movie.movie_id,
            "title": movie.title,
            "release_year": movie.release_year
        })

        return movie

    async def update_movie(self, command: UpdateMovieCommand) -> Movie:
        """
        Updates existing movie metadata under the Movie Service ownership boundary.
        """
        movie = await self.repository.get_by_id(command.movie_id)
        if not movie:
            raise ValueError("Movie not found.")

        if command.title is not None:
            if command.title != movie.title and await self.repository.exists_by_title(command.title):
                raise ValueError("Movie with this title already exists.")
            movie.title = command.title
        if command.description is not None:
            movie.description = command.description
        if command.release_year is not None:
            movie.release_year = command.release_year

        await self.repository.save(movie)

        await self.event_publisher.publish_movie_updated_event({
            "movie_id": movie.movie_id,
            "title": movie.title,
            "description": movie.description,
            "release_year": movie.release_year
        })

        return movie

    async def deactivate_movie(self, command: DeactivateMovieCommand) -> Movie:
        """
        Marks a movie as deleted or inactive without coupling directly to dependent services.
        """
        movie = await self.repository.get_by_id(command.movie_id)
        if not movie:
            raise ValueError("Movie not found.")

        movie.status = MovieStatus.INACTIVE
        await self.repository.save(movie)

        await self.event_publisher.publish_movie_deleted_event({
            "movie_id": movie.movie_id
        })

        return movie

    async def update_movie_cast(self, command: UpdateMovieCastCommand) -> Movie:
        """
        Updates movie-domain cast and creator associations.
        """
        movie = await self.repository.get_by_id(command.movie_id)
        if not movie:
            raise ValueError("Movie not found.")

        movie.cast = command.cast
        await self.repository.save(movie)

        await self.event_publisher.publish_movie_updated_event({
            "movie_id": movie.movie_id,
            "cast": [{"name": c.name, "role": c.role} for c in movie.cast]
        })

        return movie
