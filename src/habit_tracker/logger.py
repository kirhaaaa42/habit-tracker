import logging
from pathlib import Path


def setup_logger(verbose=False):
    """Настраивает запись сообщений в консоль и файл."""

    log_level = logging.DEBUG if verbose else logging.INFO

    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=log_level,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_path, encoding="utf-8"),
            logging.StreamHandler()
        ],
        force=True
    )