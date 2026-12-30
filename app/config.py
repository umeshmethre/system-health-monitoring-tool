import os
from pathlib import Path
from dotenv import load_dotenv

# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from .env
load_dotenv(BASE_DIR / ".env")

# Application settings
APP_ENV = os.getenv("APP_ENV", "development")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

# Database settings
DATABASE_NAME = os.getenv("DATABASE_NAME", "system_health.db")
DB_PATH = BASE_DIR / DATABASE_NAME