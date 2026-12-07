"""HTTP API for searching the fictional job feed."""
from pathlib import Path
from fastapi import FastAPI, Query
from jobfeed.feed import load, search

ROOT = Path(__file__).resolve().parent
JOBS_FILE = ROOT / "data" / "jobs.json"

app = FastAPI(title="Beep Job Feed API", version="1.0.0")

@app.get("/jobs")
def get_jobs(
    city: str | None = Query(default=None, description="Filter by city"),
    q: str | None = Query(default=None, description="Search text in job title"),
    fresher_only: bool = Query(default=True, description="Only show fresher-friendly jobs"),
):
    """Return matching jobs, newest first."""
    return search(load(JOBS_FILE), city=city, role_contains=q, fresher_only=fresher_only)
