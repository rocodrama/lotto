from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes import lotto, settings


def create_app() -> FastAPI:
    app = FastAPI(title="Lotto Auto")

    app.mount("/static", StaticFiles(directory="app/static"), name="static")
    app.include_router(lotto.router)
    app.include_router(settings.router)

    return app


app = create_app()
