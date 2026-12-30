import logging
from pathlib import Path

from app.config import LOG_LEVEL

# Find the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Create logs folder
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Log file location
LOG_FILE = LOG_DIR / "app.log"

# Configure logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

# Create application logger
logger = logging.getLogger("system_health_monitor")
