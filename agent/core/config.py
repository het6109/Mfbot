"""
Application configuration.

Every configurable value in the application should live here.
"""

from pathlib import Path

# Project Root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Database
DATABASE_PATH = PROJECT_ROOT / "mf.db"

# Ollama
OLLAMA_MODEL = "qwen2.5:3b"
OLLAMA_HOST = "http://127.0.0.1:11434"

# API
API_HOST = "0.0.0.0"
API_PORT = 8000

# Logging
LOG_LEVEL = "INFO"