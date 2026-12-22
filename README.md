# Habit Tracker — трекер привычек

## 1. Описание проекта

**Habit Tracker** — консольное приложение на Python для учёта и анализа привычек.

Программа позволяет хранить список привычек, записывать даты их выполнения, рассчитывать наиболее длинные серии последовательного выполнения, фильтровать привычки и получать статистику.

Каждая привычка содержит следующие поля:

- `name` — название привычки;
- `category` — категория;
- `goal_per_week` — недельная цель;
- `dates` — список дат выполнения.

## 2. Структура проекта

```text
habit-tracker/
├── main.py
├── pytest.ini
├── README.md
├── data/
│   ├── habits.json
│   ├── output.json
│   └── app.log
├── src/
│   └── habit_tracker/
│       ├── __init__.py
│       ├── logger.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
├── tests/
│   ├── test_factories.py
│   ├── test_analyzers.py
│   ├── test_pipeline.py
│   ├── test_decorators.py
│   └── test_logger.py
├── examples/
│   └── demo_usage.sh
└── htmlcov/
    └── index.html
```

## 3. Используемые технологии

- Python 3.14
- JSON для хранения данных
- pathlib для работы с путями к файлам
- argparse для обработки аргументов командной строки
- logging для ведения журнала программы
- pytest для автоматического тестирования
- pytest-cov для проверки покрытия кода тестами
- cProfile для профилирования программы

## 4. Пример входных данных

Данные хранятся в формате JSON.

```json
[
    {
        "name": "Зарядка",
        "category": "здоровье",
        "goal_per_week": 5,
        "dates": [
            "2026-12-01",
            "2026-12-02",
            "2026-12-03"
        ]
    },
    {
        "name": "Чтение",
        "category": "учёба",
        "goal_per_week": 7,
        "dates": [
            "2026-12-01",
            "2026-12-02"
        ]
    }
]
```

## 5. Запуск программы

Для работы с проектом необходимо открыть терминал в корневой папке проекта и настроить путь к исходному коду:

```powershell
$env:PYTHONPATH = "src"
```

Получение справки:

```bash
python main.py --help
```

Обработка привычек:

```bash
python main.py -i data/habits.json -o data/output.json --mode process --min-streak 2
```

Анализ привычек по категории:

```bash
python main.py -i data/habits.json --mode analyze --category здоровье
```

Получение общей статистики:

```bash
python main.py -i data/habits.json --mode stats
```

## 6. Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| `-i`, `--input` | Путь к входному JSON-файлу |
| `-o`, `--output` | Путь для сохранения результата |
| `-m`, `--mode` | Режим работы программы |
| `-v`, `--verbose` | Подробное логирование |
| `--min-streak` | Минимальная серия выполнения |
| `--min-frequency` | Минимальное количество выполнений |
| `--category` | Фильтр по категории |
| `--help` | Вывод справки |

Доступные режимы работы: `process`, `analyze`, `stats`.

## 7. Тестирование

Для автоматического тестирования используется библиотека pytest.

Установка необходимых инструментов:

```bash
python -m pip install pytest pytest-cov
```

Запуск всех тестов:

```bash
python -m pytest -v
```

Проверка покрытия кода:

```bash
python -m pytest --cov=habit_tracker --cov-report=term-missing -v
```

Создание HTML-отчёта:

```bash
python -m pytest --cov=habit_tracker --cov-report=html
```

После выполнения отчёт находится в папке `htmlcov`, файл `index.html`.

### Результаты тестирования

- Всего автоматических тестов: 24.
- Успешно пройдено: 24.
- Ошибок: 0.
- Общее покрытие кода: 100%.
- Проверено строк кода: 134 из 134.

## 8. Профилирование

Для анализа производительности программы используется стандартный модуль Python `cProfile`.

Пример запуска профилирования:

```bash
python -m cProfile -s cumulative main.py --mode stats
```

Профилирование позволяет определить, какие функции занимают больше всего времени выполнения, и выявить участки программы, которые потенциально можно оптимизировать.

## 9. Автор проекта

**Автор:** Кира Собянина  
**Направление:** ИКНТ, ПГНИУ  
**Учебная группа:** ИТ-2  
**GitHub:** github.com/kirhaaaa42/habit-tracker