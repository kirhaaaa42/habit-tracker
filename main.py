import argparse
import logging
import sys

from pathlib import Path

from habit_tracker.factories import (
    create_streak_filter,
    create_frequency_filter,
    create_category_filter,
)
from habit_tracker.pipeline import HabitPipeline
from habit_tracker.logger import setup_logger
from habit_tracker.analyzers import (
    HabitTracker,
    calculate_completion_rate,
    group_by_category,
)


def create_parser():
    """Создаёт настройки командной строки."""

    parser = argparse.ArgumentParser(
        description="Трекер привычек"
    )

    parser.add_argument(
        "-i", "--input",
        default="data/habits.json",
        help="Путь к файлу с привычками"
    )

    parser.add_argument(
        "-o", "--output",
        default="data/output.json",
        help="Путь для сохранения результата"
    )

    parser.add_argument(
        "-m", "--mode",
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы программы"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Подробное логирование"
    )

    parser.add_argument(
        "--min-streak",
        type=int,
        default=1,
        help="Минимальная серия выполнения"
    )

    parser.add_argument(
        "--min-frequency",
        type=int,
        default=1,
        help="Минимальное количество выполнений"
    )

    parser.add_argument(
        "--category",
        help="Фильтр по категории"
    )

    return parser


def main():
    """Запускает программу."""

    parser = create_parser()
    args = parser.parse_args()

    setup_logger(args.verbose)

    input_path = Path(args.input)

    if not input_path.exists():
        logging.error("Файл не найден: %s", input_path)
        return 1

    try:
        if args.mode == "process":
            filters = [
                create_streak_filter(args.min_streak),
                create_frequency_filter(args.min_frequency),
            ]

            if args.category:
                filters.append(
                    create_category_filter(args.category)
                )

            pipeline = HabitPipeline(filters)
            result = pipeline.process(
                args.input,
                args.output
            )

            logging.info(
                "Обработано привычек: %s",
                len(result)
            )

        elif args.mode == "analyze":
            tracker = HabitTracker.from_json(args.input)

            if args.category:
                habits = create_category_filter(
                    args.category
                )(tracker())
            else:
                habits = tracker()

            for habit in habits:
                streak = calculate_completion_rate(habit)
                logging.info(
                    "%s — выполнение цели: %.1f%%",
                    habit["name"],
                    streak
                )

        elif args.mode == "stats":
            tracker = HabitTracker.from_json(args.input)
            categories = group_by_category(tracker())

            logging.info(
                "Всего привычек: %s",
                len(tracker)
            )

            for category, habits in categories.items():
                logging.info(
                    "%s: %s привычек",
                    category,
                    len(habits)
                )

        return 0

    except (ValueError, OSError, TypeError) as error:
        logging.error("Ошибка обработки: %s", error)
        return 1


if __name__ == "__main__":
    sys.exit(main())