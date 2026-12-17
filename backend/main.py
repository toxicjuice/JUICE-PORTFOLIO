from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from backend.api.routes import router as contact_router

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(
    title="JUICE PORTFOLIO",
    description="Backend services for the JUICE PORTFOLIO website.",
    version="1.0.0"
)

app.include_router(
    contact_router,
    prefix="/api/v1",
    tags=["Contact"]
)


# Serve the four portfolio pages
@app.get("/")
def home():
    return FileResponse(BASE_DIR / "index.html")


@app.get("/{page_name}.html")
def portfolio_pages(page_name: str):
    allowed_pages = {"index", "about", "projects", "contact"}

    if page_name not in allowed_pages:
        return {"error": "Page not found"}

    return FileResponse(BASE_DIR / f"{page_name}.html")


# Serve the root-level CSS and JavaScript files
@app.get("/style.css")
def stylesheet():
    return FileResponse(BASE_DIR / "style.css", media_type="text/css")


@app.get("/script.js")
def javascript():
    return FileResponse(BASE_DIR / "script.js", media_type="application/javascript")


# Serve the profile image
@app.get("/srv.jpeg")
def profile_image():
    return FileResponse(BASE_DIR / "srv.jpeg", media_type="image/jpeg")
