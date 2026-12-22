import logging

from habit_tracker.decorators.tools import (
    log_calls,
    count_calls,
    retry,
)


def test_log_calls(caplog):
    @log_calls
    def say_hello():
        return "Привет"

    with caplog.at_level(logging.INFO):
        result = say_hello()

    assert result == "Привет"
    assert "Вызвана функция say_hello" in caplog.text


def test_count_calls():
    @count_calls
    def add(a, b):
        return a + b

    assert add(2, 3) == 5
    assert add(4, 5) == 9
    assert add.calls == 2


def test_retry_success():
    attempts = {"count": 0}

    @retry(3)
    def unstable_function():
        attempts["count"] += 1

        if attempts["count"] < 3:
            raise ValueError("Ошибка")

        return "Успех"

    result = unstable_function()

    assert result == "Успех"
    assert attempts["count"] == 3


def test_retry_failure():
    @retry(2)
    def failing_function():
        raise ValueError("Ошибка")

    try:
        failing_function()
        assert False
    except ValueError:
        assert True