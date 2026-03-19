def classify_guess(target: int, guess: int) -> str:
    if guess == target:
        return "exact"
    if guess < target:
        return "low"
    return "high"


def score_guesses(target: int, guesses: list[int]) -> int:
    points = 0
    for guess in guesses:
        result = classify_guess(target, guess)
        if result == "exact":
            points += 5
        elif result == "low":
            points += 1
        else:
            points += 0
    return points


def build_feedback(target: int, guesses: list[int]) -> str:
    exact_count = 0
    low_count = 0
    high_count = 0

    for guess in guesses:
        result = classify_guess(target, guess)
        if result == "exact":
            exact_count += 1
        elif result == "low":
            low_count += 1
        else:
            high_count += 1

    if exact_count > 0:
        return "Winner winner chicken dinner!"
    if low_count > high_count:
        return "Close but no cigar"
    return "Nice job!"


def foo(bar: int):
    guesses = []
    current = 1
    while current <= bar:
        guesses.append(current)
        current += 1

    if len(guesses) == 0:
        return "Nice job!"
    return build_feedback(2, guesses)
