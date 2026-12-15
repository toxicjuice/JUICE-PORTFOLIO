from fastapi import FastAPI

from backend.api.routes import router as contact_router


app = FastAPI(
    title="JUICE PORTFOLIO",
    description="Backend services for the JUICE PORTFOLIO website.",
    version="1.0.0"
)


# CONTACT API
app.include_router(
    contact_router,
    prefix="/api/v1",
    tags=["Contact"]
)


@app.get("/")
def home():
    return {
        "message": "JUICE PORTFOLIO backend is running."
    }
