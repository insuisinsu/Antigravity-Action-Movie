import uuid
from app.contracts.review_contracts import CreateOrUpdateRatingCommand, DeleteRatingCommand
from app.domain.review_entities import Rating
from app.ports.review_ports import RatingRepositoryPort, MovieValidationPort
from app.events.review_events import ReviewEventPublisher

class RatingCommandService:
    def __init__(
        self,
        repo: RatingRepositoryPort,
        movie_validator: MovieValidationPort,
        publisher: ReviewEventPublisher
    ):
        self.repo = repo
        self.movie_validator = movie_validator
        self.publisher = publisher

    async def create_or_update_rating(self, cmd: CreateOrUpdateRatingCommand) -> Rating:
        if not await self.movie_validator.verify_movie_exists_for_review(cmd.movie_id):
            raise ValueError("Movie not found")
        
        rating = await self.repo.get_by_movie_and_author(cmd.movie_id, cmd.author_id)
        if rating:
            rating.score = cmd.score
        else:
            rating = Rating(
                rating_id=str(uuid.uuid4()),
                movie_id=cmd.movie_id,
                author_id=cmd.author_id,
                score=cmd.score
            )
        await self.repo.save(rating)
        
        await self.publisher.publish_rating_updated_event({
            "movie_id": cmd.movie_id,
            "author_id": cmd.author_id,
            "score": cmd.score
        })
        return rating

    async def delete_rating(self, cmd: DeleteRatingCommand) -> None:
        rating = await self.repo.get_by_movie_and_author(cmd.movie_id, cmd.author_id)
        if not rating:
            raise ValueError("Rating not found")
        await self.repo.delete(rating.rating_id)
        await self.publisher.publish_rating_updated_event({
            "movie_id": cmd.movie_id,
            "author_id": cmd.author_id,
            "score": 0.0 # representing deletion logic could trigger a recount downstream
        })
