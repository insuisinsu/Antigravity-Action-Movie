from fastapi import APIRouter


router = APIRouter(prefix="/movies", tags=["Movies"])


@router.get("")
async def get_movie_list_route(query: object) -> object:
    """
    Accepts a public movie list query request and delegates the operation to
    MovieQueryService.get_movie_list.

    This route should contain transport-level responsibilities only, such as:
    - Parsing HTTP query parameters.
    - Converting them into the application query contract.
    - Returning the application result through the API response standard.

    No movie-domain decision logic should be implemented inside this route.
    """
    ...


@router.get("/{movie_id}")
async def get_movie_detail_route(movie_id: str) -> object:
    """
    Accepts a public movie detail request and delegates the operation to
    MovieQueryService.get_movie_detail.

    The route is responsible only for adapting the HTTP path parameter into
    an application-level query object.
    """
    ...
