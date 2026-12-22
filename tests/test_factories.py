from habit_tracker.factories import (
    create_streak_filter,
    create_frequency_filter,
    create_category_filter,
    create_pipeline,
)


def test_streak_filter():
    habits = [
        {"name": "Зарядка", "longest_streak": 5},
        {"name": "Чтение", "longest_streak": 2},
    ]

    filter_function = create_streak_filter(3)
    result = filter_function(habits)

    assert len(result) == 1
    assert result[0]["name"] == "Зарядка"


def test_frequency_filter():
    habits = [
        {"name": "Зарядка", "dates": ["01", "02", "03"]},
        {"name": "Чтение", "dates": ["01"]},
    ]

    filter_function = create_frequency_filter(2)
    result = filter_function(habits)

    assert len(result) == 1
    assert result[0]["name"] == "Зарядка"


def test_category_filter():
    habits = [
        {"name": "Зарядка", "category": "здоровье"},
        {"name": "Чтение", "category": "учёба"},
    ]

    filter_function = create_category_filter("здоровье")
    result = filter_function(habits)

    assert len(result) == 1
    assert result[0]["name"] == "Зарядка"


def test_category_filter_ignores_case():
    habits = [
        {"name": "Зарядка", "category": "Здоровье"},
    ]

    filter_function = create_category_filter("здоровье")
    result = filter_function(habits)

    assert len(result) == 1


def test_pipeline():
    habits = [
        {"name": "Зарядка", "longest_streak": 5},
        {"name": "Чтение", "longest_streak": 2},
    ]

    filters = [
        create_streak_filter(3),
    ]

    pipeline = create_pipeline(filters)
    result = pipeline(habits)

    assert len(result) == 1
    assert result[0]["name"] == "Зарядка"