import os
import sys

from loguru import logger

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

logger.remove()  # Elimina configuració per defecte
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level}</level> | <cyan>{module}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",  # noqa: E501
    level=LOG_LEVEL,
    enqueue=True,  # Async-safe
    backtrace=True,  # Mostra traces més detallades
    diagnose=True,  # Analitza errors amb més info
)

# Opcional: log to file
# logger.add("logs/app.log", rotation="1 week", retention="1 month", level="DEBUG")  # noqa: E501, ERA001

__all__ = ["logger"]
