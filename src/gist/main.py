from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from importlib import resources
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from prometheus_fastapi_instrumentator import Instrumentator

from .api.routes import router as api_router
from .logger import logger
from .version import __version__

logger.info("Starting FastAPI application")


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """FastAPI lifespan context manager.

    Mounts the '/static' route to serve static files bundled inside the
    'gist/static' directory. Ensures the static directory exists
    and is accessible at runtime.

    Raises:
        RuntimeError: If the static directory is not found in the package.

    """
    static_dir_ref = resources.files("gist") / "static"

    if not static_dir_ref.is_dir():
        raise RuntimeError("Static directory not found in the package!")  # noqa: EM101, TRY003

    with resources.as_file(static_dir_ref) as static_dir:
        app.mount("/static", StaticFiles(directory=static_dir), name="static")
        logger.info(f"Mounted static files from {static_dir} at '/static'")
        yield


app = FastAPI(title="gist", lifespan=lifespan)


@app.exception_handler(Exception)
async def global_exception_handler(_request: Request, exc: Exception) -> JSONResponse:
    """Handle all unexpected exceptions."""
    logger.exception(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal Server Error"},
    )


@app.get("/", include_in_schema=False)
async def root() -> RedirectResponse:
    """Redirect to /static/index.html."""
    return RedirectResponse(url="/static/index.html")


@app.get("/favicon.ico", include_in_schema=False)
async def favicon() -> FileResponse:
    """Serve favicon.ico."""
    static_dir = Path(__file__).parent / "static"
    return FileResponse(static_dir / "favicon.ico")


# Simple health check
@app.get("/health", tags=["meta"])
async def health() -> dict:
    """Return a simple health check response."""
    return {"status": "ok", "version": __version__}


# App version endpoint
@app.get("/version", tags=["meta"])
async def version() -> dict:
    """Return the module version."""
    return {"version": __version__}


# Prometheus metrics
Instrumentator().instrument(app).expose(app, include_in_schema=False)

# Include routes
app.include_router(api_router)

# # Static files
