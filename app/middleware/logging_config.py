"""
Logging configuration
"""
import logging
import json
from logging.handlers import RotatingFileHandler
import sys


def setup_logging(name: str) -> logging.Logger:
    """
    Setup structured logging
    """
    logger = logging.getLogger(name)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.DEBUG)
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    console_handler.setFormatter(formatter)
    
    logger.addHandler(console_handler)
    logger.setLevel(logging.INFO)
    
    return logger
