import logging

from habit_tracker.logger import setup_logger


def test_setup_logger_creates_log_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    setup_logger()

    logger = logging.getLogger()
    logger.info("Тестовое сообщение")

    log_file = tmp_path / "data" / "app.log"

    for handler in logger.handlers:
        handler.flush()

    assert log_file.exists()
    assert "Тестовое сообщение" in log_file.read_text(
        encoding="utf-8"
    )


def test_setup_logger_verbose():
    setup_logger(verbose=True)

    logger = logging.getLogger()

    assert logger.level == logging.DEBUG