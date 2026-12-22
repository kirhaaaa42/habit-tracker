
def create_streak_filter(min_streak):
    """Фильтр привычек по минимальной длине серии."""

    def filter_habits(habits):
        return [
            habit for habit in habits
            if habit.get("longest_streak", 0) >= min_streak
        ]

    return filter_habits


def create_frequency_filter(min_per_week):
    """Фильтр привычек по минимальной частоте выполнения."""

    def filter_habits(habits):
        return [
            habit for habit in habits
            if len(habit.get("dates", [])) >= min_per_week
        ]

    return filter_habits


def create_category_filter(category):
    """Фильтр привычек по категории."""

    def filter_habits(habits):
        return [
            habit for habit in habits
            if habit.get("category", "").lower() == category.lower()
        ]

    return filter_habits


def create_pipeline(filters):
    """Создаёт последовательность фильтров."""

    def process(habits):
        result = habits

        for filter_function in filters:
            result = filter_function(result)

        return result

    return process
