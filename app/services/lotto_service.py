import random


def generate_lotto_games(fixed_numbers: list[int] | None = None) -> list[list[int]]:
    fixed_numbers = fixed_numbers or []
    games: list[list[int]] = []

    if fixed_numbers:
        games.append(_generate_game(fixed_numbers=fixed_numbers))

    while len(games) < 5:
        game = _generate_game()
        if game not in games:
            games.append(game)

    return games


def _generate_game(fixed_numbers: list[int] | None = None) -> list[int]:
    fixed_numbers = sorted(set(fixed_numbers or []))
    remaining_count = 6 - len(fixed_numbers)
    pool = [number for number in range(1, 46) if number not in fixed_numbers]
    return sorted(fixed_numbers + random.sample(pool, remaining_count))
