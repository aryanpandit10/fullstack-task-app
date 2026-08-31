import sys
import os
from loguru import logger

LOGS_DIR = "logs"
os.makedirs(LOGS_DIR, exist_ok=True)

# Remove default handler
logger.remove()

# Console logger (Colorized)
logger.add(
    sys.stdout,
    colorize=True,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="INFO",
)

# File logger for persistent audit records (Rotates at 10 MB, kept for 10 days)
logger.add(
    os.path.join(LOGS_DIR, "app.log"),
    rotation="10 MB",
    retention="10 days",
    compression="zip",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="DEBUG",
)