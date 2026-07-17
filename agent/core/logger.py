"""
Central logger for the application.
"""

import logging

from agent.core.config import LOG_LEVEL


logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
)

logger = logging.getLogger("mfdata")