"""Logger configuration for the content analysis system."""
import sys
from loguru import logger
from pathlib import Path


def setup_logger(log_dir: str = "logs", console_level: str = "INFO"):
    """
    Setup Loguru logger with console and file handlers.

    Args:
        log_dir: Directory for log files
        console_level: Log level for console output
    """
    # Remove default handler
    logger.remove()

    # Create logs directory if it doesn't exist
    Path(log_dir).mkdir(parents=True, exist_ok=True)

    # Console handler with color
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level=console_level,
        colorize=True
    )

    # File handler - all logs
    logger.add(
        f"{log_dir}/app.log",
        rotation="10 MB",
        retention="7 days",
        compression="zip",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level="DEBUG"
    )

    # File handler - errors only
    logger.add(
        f"{log_dir}/errors.log",
        rotation="10 MB",
        retention="30 days",
        compression="zip",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level="ERROR"
    )

    return logger


# Initialize logger on import
setup_logger()
