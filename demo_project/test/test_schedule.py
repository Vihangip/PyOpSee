from schedule import (
    WeekDigest,
    WeekPlanner,
    classify_day_load,
    plan_focus_blocks,
    streak_bonus,
    weekly_summary,
)


def test_classify_day_load_no_data():
    assert classify_day_load([]) == "no-data"


def test_classify_day_load_overloaded_by_total():
    assert classify_day_load([5, 5, 5, 5, 5, 5]) == "overloaded"


def test_classify_day_load_overloaded_by_heavy_days():
    assert classify_day_load([6, 6, 6, 1]) == "overloaded"


def test_classify_day_load_underloaded():
    assert classify_day_load([1, 2, 1, 3]) == "underloaded"


def test_classify_day_load_balanced():
    assert classify_day_load([3, 4, 2, 5]) == "balanced"


def test_plan_focus_blocks_branching():
    assert plan_focus_blocks([1, 3, 6]) == [1, 2, 3]


def test_weekly_summary_combines_functions():
    summary = weekly_summary([2, 4, 6, 1])
    assert summary == {
        "status": "balanced",
        "days": 4,
        "blocks": 7,
        "streak_bonus": 3,
    }


def test_class_methods_match_top_level_functions():
    tasks = [1, 4, 7, 2]
    planner = WeekPlanner(tasks)
    assert planner.classify_load() == classify_day_load(tasks)
    assert planner.focus_blocks() == plan_focus_blocks(tasks)


def test_class_weekly_summary():
    planner = WeekPlanner([6, 6, 1])
    assert planner.weekly_summary() == {
        "status": "balanced",
        "days": 3,
        "blocks": 7,
        "streak_bonus": 3,
    }


def test_streak_bonus_small_run():
    assert streak_bonus(1) == 1


def test_week_planner_heaviest_day_index():
    assert WeekPlanner([1, 9, 3]).heaviest_day_index() == 1


def test_week_digest_peak_and_medium_band():
    digest = WeekDigest([1, 4, 2])
    assert digest.peak_load() == 4
    assert digest.load_band() == "medium"


def test_week_digest_slack_when_under_target():
    assert WeekDigest([1, 1]).slack_score(10) == 8
