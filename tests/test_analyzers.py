import json

from habit_tracker.analyzers import (
    HabitTracker,
    calculate_streak,
    calculate_completion_rate,
    group_by_category,
)


def test_create_tracker_from_list():
    habits = [{"name": "Зарядка"}]

    tracker = HabitTracker.from_habits_list(habits)

    assert tracker.habits == habits


def test_create_tracker_from_json(tmp_path):
    habits = [{"name": "Чтение"}]
    file_path = tmp_path / "habits.json"

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(habits, file)

    tracker = HabitTracker.from_json(file_path)

    assert tracker.habits == habits


def test_tracker_length():
    habits = [
        {"name": "Зарядка"},
        {"name": "Чтение"},
    ]

    tracker = HabitTracker(habits)

    assert len(tracker) == 2


def test_tracker_string():
    tracker = HabitTracker([{"name": "Зарядка"}])

    assert str(tracker) == "Трекер привычек: 1 привычек"


def test_tracker_call():
    habits = [{"name": "Зарядка"}]
    tracker = HabitTracker(habits)

    assert tracker() == habits


def test_tracker_iteration():
    habits = [
        {"name": "Зарядка"},
        {"name": "Чтение"},
    ]

    tracker = HabitTracker(habits)

    assert list(tracker) == habits


def test_calculate_streak():
    dates = [
        "2026-12-01",
        "2026-12-02",
        "2026-12-03",
        "2026-12-05",
        "2026-12-06",
    ]

    assert calculate_streak(dates) == 3


def test_calculate_streak_empty():
    assert calculate_streak([]) == 0


def test_calculate_completion_rate():
    habit = {
        "goal_per_week": 5,
        "dates": ["2026-12-01", "2026-12-02", "2026-12-03"],
    }

    assert calculate_completion_rate(habit) == 60


def test_calculate_completion_rate_without_goal():
    habit = {"goal_per_week": 0, "dates": []}

    assert calculate_completion_rate(habit) == 0


def test_group_by_category():
    habits = [
        {"name": "Зарядка", "category": "здоровье"},
        {"name": "Медитация", "category": "здоровье"},
        {"name": "Чтение", "category": "учёба"},
    ]

    result = group_by_category(habits)

    assert len(result["здоровье"]) == 2
    assert len(result["учёба"]) == 1