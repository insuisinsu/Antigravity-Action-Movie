from fastapi import APIRouter


router = APIRouter(prefix="/reviews", tags=["Reviews"])


@router.post("")
async def create_review_route(command: object) -> object:
    """
    Accepts a protected review creation request and delegates the operation to
    ReviewCommandService.create_review.

    This route handles request adaptation only and must not implement review policies,
    movie existence validation, or event publishing logic.
    """
    ...


@router.get("")
async def get_reviews_by_movie_route(query: object) -> object:
    """
    Accepts a public movie review list request and delegates the operation to
    ReviewQueryService.get_reviews_by_movie.

    The route should preserve query-level transport mapping while leaving pagination,
    visibility rules, and filtering semantics to the application layer.
    """
    ...
