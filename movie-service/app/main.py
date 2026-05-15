from fastapi import FastAPI


def create_app() -> FastAPI:
    """
    Creates and configures the Movie Service web application.

    This factory function should be responsible for:
    - Instantiating the FastAPI application object.
    - Registering API routers.
    - Registering exception handlers.
    - Registering startup/shutdown lifecycle hooks.
    - Exposing health-check endpoints if required.

    Business logic must not be implemented inside this function.
    """
    ...


app = create_app()
