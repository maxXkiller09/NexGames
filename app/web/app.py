from pathlib import Path

from fastapi import FastAPI, Response
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.games.catalogue import GAMES

app = FastAPI(title="NexGames API", version="0.1.0")
WEB_DIR = Path(__file__).resolve().parents[2] / "web"
app.mount("/static", StaticFiles(directory=WEB_DIR / "static"), name="static")


@app.get("/health")
async def health():
    return {"status": "ok", "service": "nexgames"}


@app.head("/health", include_in_schema=False)
async def health_head():
    return Response(status_code=200)


@app.get("/api/games")
async def list_games():
    return {"games": GAMES}


@app.get("/app", include_in_schema=False)
async def mini_app():
    return FileResponse(WEB_DIR / "index.html")
