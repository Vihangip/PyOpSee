from constants import EXACT, LOW


def normalize_limit(value: int) -> int:
    if value < 0:
        return 0
    if value > 12:
        return 12
    return value


def build_guess_sequence(limit: int) -> list[int]:
    guesses = []
    current = 1
    while current <= limit:
        if current % 2 == 0:
            guesses.append(current)
        else:
            guesses.append(current)
        current += 1
    return guesses


def points_for_result(result: str) -> int:
    if result == EXACT:
        return 5
    if result == LOW:
        return 1
    return 0
