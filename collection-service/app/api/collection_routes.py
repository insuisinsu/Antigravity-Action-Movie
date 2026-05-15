from fastapi import APIRouter


router = APIRouter(prefix="/collections", tags=["Collections"])


@router.post("")
async def create_collection_route(command: object) -> object:
    """
    Accepts a protected collection creation request and delegates the operation to
    CollectionCommandService.create_collection.

    This route should not create domain entities directly and should not interact
    with persistence adapters.
    """
    ...


@router.post("/{collection_id}/items")
async def add_movie_to_collection_route(collection_id: str, command: object) -> object:
    """
    Accepts a protected request to add a movie reference to a collection and delegates
    the operation to CollectionCommandService.add_movie_to_collection.

    Resource ownership and movie validity must be enforced in the application layer,
    not in this route function.
    """
    ...
