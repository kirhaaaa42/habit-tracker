import json
from pathlib import Path
from datetime import date


class HabitTracker:
    """Хранит привычки и предоставляет методы для работы с ними."""

    def __init__(self, habits):
        self.habits = habits

    @classmethod
    def from_json(cls, path):
        """Загружает привычки из JSON-файла."""

        path = Path(path)

        with path.open("r", encoding="utf-8") as file:
            habits = json.load(file)

        return cls(habits)

    @classmethod
    def from_habits_list(cls, habits):
        """Создаёт трекер из готового списка привычек."""

        return cls(habits)

    def __len__(self):
        """Возвращает количество привычек."""

        return len(self.habits)

    def __str__(self):
        """Возвращает текстовое описание трекера."""

        return f"Трекер привычек: {len(self.habits)} привычек"

    def __call__(self):
        """Возвращает список привычек."""

        return self.habits

    def __iter__(self):
        """Позволяет перебирать привычки циклом."""

        return iter(self.habits)


def calculate_streak(dates):
    """Рассчитывает самую длинную непрерывную серию выполнения."""

    if not dates:
        return 0

    sorted_dates = sorted(set(dates))

    longest_streak = 1
    current_streak = 1

    for index in range(1, len(sorted_dates)):
        previous_date = date.fromisoformat(sorted_dates[index - 1])
        current_date = date.fromisoformat(sorted_dates[index])

        difference = (current_date - previous_date).days

        if difference == 1:
            current_streak += 1
        else:
            current_streak = 1

        longest_streak = max(longest_streak, current_streak)

    return longest_streak


def calculate_completion_rate(habit):
    """Рассчитывает процент выполнения недельной цели."""

    goal = habit.get("goal_per_week", 0)

    if goal <= 0:
        return 0

    dates = habit.get("dates", [])
    completed = len(dates)

    return min(completed / goal * 100, 100)


def group_by_category(habits):
    """Группирует привычки по категориям."""

    result = {}

    for habit in habits:
        category = habit.get("category", "без категории")

        if category not in result:
            result[category] = []

        result[category].append(habit)

    return result