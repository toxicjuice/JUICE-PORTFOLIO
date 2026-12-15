from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routes import router as contact_router


app = FastAPI(
    title="JUICE PORTFOLIO",
    description="Backend services for the JUICE PORTFOLIO website.",
    version="1.0.0"
)


# ALLOW GITHUB PAGES TO CONNECT
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://toxicjuice.github.io"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# CONTACT API
app.include_router(
    contact_router,
    prefix="/api/v1",
    tags=["Contact"]
)


# FRONTEND DIRECTORY
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"


# SERVE FRONTEND FILES
app.mount(
    "/site",
    StaticFiles(directory=FRONTEND_DIR),
    name="frontend"
)


@app.get("/")
def home():
    return {
        "message": "JUICE PORTFOLIO backend is running."
    }
