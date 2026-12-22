import json

from habit_tracker.pipeline import HabitPipeline
from habit_tracker.factories import create_streak_filter


def test_pipeline_process(tmp_path):
    habits = [
        {
            "name": "Зарядка",
            "category": "здоровье",
            "goal_per_week": 5,
            "dates": [
                "2026-12-01",
                "2026-12-02",
                "2026-12-03",
            ],
        },
        {
            "name": "Чтение",
            "category": "учёба",
            "goal_per_week": 7,
            "dates": [
                "2026-12-01",
            ],
        },
    ]

    input_path = tmp_path / "input.json"
    output_path = tmp_path / "output.json"

    with input_path.open("w", encoding="utf-8") as file:
        json.dump(habits, file)

    filters = [create_streak_filter(3)]
    pipeline = HabitPipeline(filters)

    result = pipeline.process(input_path, output_path)

    assert len(result) == 1
    assert result[0]["name"] == "Зарядка"
    assert result[0]["longest_streak"] == 3
    assert output_path.exists()


def test_pipeline_without_filters(tmp_path):
    habits = [
        {
            "name": "Чтение",
            "category": "учёба",
            "goal_per_week": 7,
            "dates": ["2026-12-01"],
        },
    ]

    input_path = tmp_path / "input.json"
    output_path = tmp_path / "output.json"

    with input_path.open("w", encoding="utf-8") as file:
        json.dump(habits, file)

    pipeline = HabitPipeline()
    result = pipeline.process(input_path, output_path)

    assert len(result) == 1
    assert result[0]["name"] == "Чтение"