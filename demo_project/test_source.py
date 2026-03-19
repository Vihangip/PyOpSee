from source import build_feedback, classify_guess, foo, score_guesses


def test_classify_guess_exact():
    assert classify_guess(3, 3) == "exact"


def test_classify_guess_low_and_high():
    assert classify_guess(4, 2) == "low"
    assert classify_guess(4, 6) == "high"


def test_score_guesses_mixed_results():
    guesses = [1, 2, 5, 2]
    assert score_guesses(2, guesses) == 11


def test_build_feedback_winner_path():
    guesses = [1, 2, 3]
    assert build_feedback(2, guesses) == "Winner winner chicken dinner!"


def test_build_feedback_close_path():
    guesses = [1, 1, 1, 3]
    assert build_feedback(2, guesses) == "Close but no cigar"


def test_build_feedback_nice_job_path():
    guesses = [3, 4, 5]
    assert build_feedback(2, guesses) == "Nice job!"


def test_foo_small_value():
    assert foo(1) == "Close but no cigar"


def test_foo_hits_winner_when_two_included():
    assert foo(2) == "Winner winner chicken dinner!"


def test_foo_zero_value():
    assert foo(0) == "Nice job!"