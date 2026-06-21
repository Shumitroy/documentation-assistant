"""
Logging utility for the Documentation Assistant.
"""

import logging
from pathlib import Path


def setup_logger() -> logging.Logger:
    """
    Configure and return the project logger.

    Returns:
        logging.Logger: Configured logger instance.
    """

    # Create logs directory if it does not exist
    Path("logs").mkdir(exist_ok=True)

    logger = logging.getLogger("documentation_assistant")

    logger.setLevel(logging.INFO)

    if not logger.handlers:

        file_handler = logging.FileHandler("logs/app.log")

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger