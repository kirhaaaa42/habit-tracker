import json
from pathlib import Path

from habit_tracker.analyzers import HabitTracker, calculate_streak
from habit_tracker.factories import create_pipeline


class HabitPipeline:
    """Обрабатывает привычки с помощью последовательности фильтров."""

    def __init__(self, filters=None):
        self.filters = filters or []
        self.process_habits = create_pipeline(self.filters)

    def process(self, input_path, output_path):
        """Загружает, обрабатывает и сохраняет привычки."""

        tracker = HabitTracker.from_json(input_path)
        habits = tracker()

        for habit in habits:
            habit["longest_streak"] = calculate_streak(
                habit.get("dates", [])
            )

        result = self.process_habits(habits)

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with output_path.open("w", encoding="utf-8") as file:
            json.dump(result, file, ensure_ascii=False, indent=4)

        return result