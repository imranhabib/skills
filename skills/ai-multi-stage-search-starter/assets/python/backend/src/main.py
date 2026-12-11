import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .api.routes import search_routes
from .db.connect import BACKEND_DIR, DEFAULT_DB
from .retrieval.reasoner import RerankMode

FRONTEND_DIST = BACKEND_DIR.parent / "frontend" / "dist"


def create_app(db_path: Path = DEFAULT_DB, *, mode: RerankMode | None = None) -> FastAPI:
    selected = mode if mode is not None else os.environ.get("RERANK_MODE", "demo")
    if selected not in ("demo", "llm"):
        raise ValueError("RERANK_MODE must be demo or llm.")

    app = FastAPI(title="Multi-stage AI Search Starter")
    app.include_router(search_routes(db_path, selected))
    if FRONTEND_DIST.is_dir():
        app.mount("/", StaticFiles(directory=FRONTEND_DIST, html=True), name="frontend")
    return app


app = create_app()
