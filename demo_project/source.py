from constants import EXACT, HIGH, LOW, WIN, SECOND, LOSS
from utils import build_guess_sequence, normalize_limit, points_for_result

def classify_guess(target: int, guess: int) -> str:
    if guess == target:
        return EXACT
    if guess < target:
        return LOW
    return HIGH


def score_guesses(target: int, guesses: list[int]) -> int:
    points = 0
    for guess in guesses:
        result = classify_guess(target, guess)
        points += points_for_result(result)
    return points


def build_feedback(target: int, guesses: list[int]) -> str:
    exact_count = 0
    low_count = 0
    high_count = 0

    for guess in guesses:
        result = classify_guess(target, guess)
        if result == EXACT:
            exact_count += 1
        elif result == LOW:
            low_count += 1
        else:
            high_count += 1

    if exact_count > 0:
        return WIN
    if low_count > high_count:
        return SECOND
    return LOSS


def foo(bar: int):
    limit = normalize_limit(bar)
    guesses = build_guess_sequence(limit)

    if len(guesses) == 0:
        return LOSS
    feedback = build_feedback(2, guesses)

    if limit >= 8 and feedback == SECOND:
        return LOSS
    return feedback
