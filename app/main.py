"""FastAPI application entrypoint for Master Mariner Assessment & Interview Simulator."""

from __future__ import annotations

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routers import ces, interview, pages, pi
from app.services.seed import seed_database


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Initialize SQLite schema and seed initial question bank on startup."""
    await seed_database(force_if_empty_only=True)
    yield


app = FastAPI(
    title="Master Mariner Assessment & Interview Simulator",
    description="CES (Management Deck / Container Ship), PI Cognitive & Behavioral, and Marine Superintendent Interview Simulator.",
    version="1.0.0",
    lifespan=lifespan,
)

STATIC_DIR = Path(__file__).resolve().parent / "static"
STATIC_DIR.mkdir(parents=True, exist_ok=True)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

app.include_router(pages.router)
app.include_router(ces.router)
app.include_router(pi.router)
app.include_router(interview.router)
