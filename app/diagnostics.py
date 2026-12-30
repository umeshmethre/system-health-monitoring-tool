
import psutil
import sqlite3

from app.config import DB_PATH
from app.alerts import generate_alerts


def check_system_health():
    """Check CPU, RAM and disk health."""

    cpu_usage = psutil.cpu_percent(interval=1)
    ram_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage("/").percent

    alerts = generate_alerts(
        cpu_usage,
        ram_usage,
        disk_usage
    )

    return {
        "cpu_usage": cpu_usage,
        "ram_usage": ram_usage,
        "disk_usage": disk_usage,
        "alerts": alerts
    }


def check_database_health():
    """Check whether the SQLite database is accessible."""

    try:
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()

        cursor.execute("SELECT 1")
        cursor.fetchone()

        connection.close()

        return {
            "status": "Healthy",
            "message": "Database connection successful"
        }

    except sqlite3.Error as error:
        return {
            "status": "Critical",
            "message": str(error)
        }



def run_diagnostics():
    """Run all application diagnostics."""

    system_health = check_system_health()
    database_health = check_database_health()

    # Collect all resource statuses
    resource_statuses = [
        alert["status"].upper()
        for alert in system_health["alerts"]
    ]

    # Determine overall application status
    if (
        "CRITICAL" in resource_statuses
        or database_health["status"].upper() == "CRITICAL"
    ):
        overall_status = "Critical"

    elif "WARNING" in resource_statuses:
        overall_status = "Warning"

    else:
        overall_status = "Healthy"

    return {
        "application": {
            "status": overall_status,
            "message": f"Application health: {overall_status}"
        },
        "system": system_health,
        "database": database_health
    }

