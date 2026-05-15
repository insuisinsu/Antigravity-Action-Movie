from fastapi import FastAPI


def create_app() -> FastAPI:
    """
    Creates and configures the Collection Service web application.

    This factory should configure HTTP routes, dependency injection wiring, and
    observability hooks while preserving a clean separation from collection-domain
    application services.
    """
    ...


app = create_app()
