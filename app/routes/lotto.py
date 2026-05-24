from fastapi import APIRouter

from app.services.lotto_service import generate_lotto_games

router = APIRouter(prefix="/lotto", tags=["lotto"])


@router.get("/status")
def status() -> dict[str, str]:
    return {"status": "ready"}


@router.get("/generate")
def generate() -> dict[str, list[list[int]]]:
    games = generate_lotto_games()
    return {"games": games}
