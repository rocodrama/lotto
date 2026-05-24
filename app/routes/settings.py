from fastapi import APIRouter

router = APIRouter(prefix="/settings", tags=["settings"])


@router.get("/")
def settings_page() -> dict[str, str]:
    return {"page": "settings"}
