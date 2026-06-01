# utils/logger.py

import logging
import os
from datetime import datetime


def get_logger(name: str) -> logging.Logger:
    """
    Creates and returns a configured logger.

    Every module that needs logging calls this function:
        from utils.logger import get_logger
        logger = get_logger(__name__)
        logger.info("Navigating to login page")

    __name__ automatically becomes the module path,
    e.g. 'pages.login_page' — perfect for tracing where
    a log line came from.
    """

    # Create a logger with the given name
    logger = logging.getLogger(name)

    # Only add handlers if none exist (prevents duplicate log lines)
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)  # capture everything DEBUG and above

    # --- CONSOLE HANDLER ---
    # Prints logs to the terminal during the test run
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)  # terminal shows INFO and above
    console_format = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%H:%M:%S"
    )
    console_handler.setFormatter(console_format)

    # --- FILE HANDLER ---
    # Saves ALL logs (including DEBUG) to a file
    os.makedirs("reports/logs", exist_ok=True)
    log_filename = f"reports/logs/test_run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    file_handler = logging.FileHandler(log_filename)
    file_handler.setLevel(logging.DEBUG)
    file_format = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s:%(lineno)d | %(message)s"
    )
    file_handler.setFormatter(file_format)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger