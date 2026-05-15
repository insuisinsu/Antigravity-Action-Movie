import uuid
from app.contracts.review_contracts import (
    CreateReviewCommand, UpdateReviewCommand, DeleteReviewCommand, HideReviewByAdminCommand
)
from app.domain.review_entities import Review, ModerationStatus
from app.ports.review_ports import ReviewRepositoryPort, MovieValidationPort
from app.events.review_events import ReviewEventPublisher

class ReviewCommandService:
    def __init__(
        self,
        repo: ReviewRepositoryPort,
        movie_validator: MovieValidationPort,
        publisher: ReviewEventPublisher
    ):
        self.repo = repo
        self.movie_validator = movie_validator
        self.publisher = publisher

    async def create_review(self, cmd: CreateReviewCommand) -> Review:
        if not await self.movie_validator.verify_movie_exists_for_review(cmd.movie_id):
            raise ValueError("Movie not found")
        
        review = Review(
            review_id=str(uuid.uuid4()),
            movie_id=cmd.movie_id,
            author_id=cmd.author_id,
            content=cmd.content
        )
        await self.repo.save(review)
        await self.publisher.publish_review_created_event({
            "review_id": review.review_id,
            "movie_id": review.movie_id
        })
        return review

    async def update_review(self, cmd: UpdateReviewCommand) -> Review:
        review = await self.repo.get_by_id(cmd.review_id)
        if not review or review.author_id != cmd.author_id:
            raise ValueError("Review not found or unauthorized")
        
        review.content = cmd.content
        await self.repo.save(review)
        return review

    async def delete_review(self, cmd: DeleteReviewCommand) -> None:
        review = await self.repo.get_by_id(cmd.review_id)
        if not review or review.author_id != cmd.author_id:
            raise ValueError("Review not found or unauthorized")
        
        await self.repo.delete(cmd.review_id)
        await self.publisher.publish_review_deleted_event({
            "review_id": cmd.review_id,
            "movie_id": review.movie_id
        })

    async def hide_review_by_admin(self, cmd: HideReviewByAdminCommand) -> Review:
        review = await self.repo.get_by_id(cmd.review_id)
        if not review:
            raise ValueError("Review not found")
        review.status = ModerationStatus.HIDDEN
        await self.repo.save(review)
        await self.publisher.publish_review_deleted_event({
            "review_id": cmd.review_id,
            "movie_id": review.movie_id
        })
        return review
