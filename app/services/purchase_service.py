from app.services.lotto_service import generate_lotto_games


def mock_purchase(round_number: int) -> dict[str, object]:
    games = generate_lotto_games()
    return {
        "round_number": round_number,
        "games": games,
        "status": "success",
    }
