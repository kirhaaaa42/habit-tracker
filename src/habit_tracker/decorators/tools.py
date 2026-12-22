
import functools
import logging
import time


def log_calls(func):
    """Записывает вызовы функции в журнал."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logging.info("Вызвана функция %s", func.__name__)
        return func(*args, **kwargs)

    return wrapper


def count_calls(func):
    """Считает количество вызовов функции."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def retry(attempts):
    """Повторяет вызов функции при возникновении ошибки."""

    def decorator(func):

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(attempts):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == attempts - 1:
                        raise
                    time.sleep(0.1)

        return wrapper

    return decorator
