from fastapi import APIRouter


router = APIRouter(prefix="/search", tags=["Search"])


@router.get("/movies")
async def search_movies_route(query: object) -> object:
    """
    Accepts a public search request and delegates the operation to the appropriate
    SearchQueryService function.

    The route is responsible for mapping HTTP query parameters into a structured
    composite search query contract.
    """
    ...
