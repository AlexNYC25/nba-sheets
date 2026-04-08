from fastapi import FastAPI

from app.routers import players

app = FastAPI(
    title="NBA Sheets API",
    description="REST API for NBA player and stats data.",
    version="0.1.0",
)

app.include_router(players.router)


@app.get("/", tags=["health"])
def health_check():
    return {"status": "ok"}
