
import sqlite3
from pathlib import Path
from datetime import datetime

from app.logger import logger


# Database location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "system_health.db"


# Create database table
def create_table():

    connection = None

    try:
        connection = sqlite3.connect(DB_PATH)

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS system_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                cpu_usage REAL,
                ram_usage REAL,
                disk_usage REAL
            )
        """)

        connection.commit()

        logger.info("Database table created or verified")

    except sqlite3.Error:
        logger.exception("Failed to create database table")
        raise

    finally:
        if connection:
            connection.close()


# Save system readings
def save_reading(cpu, ram, disk):

    connection = None

    try:
        connection = sqlite3.connect(DB_PATH)

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO system_logs
            (timestamp, cpu_usage, ram_usage, disk_usage)
            VALUES (?, ?, ?, ?)
        """, (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            cpu,
            ram,
            disk
        ))

        connection.commit()

        logger.info("System reading inserted into database")

    except sqlite3.Error:
        logger.exception("Failed to save system reading")
        raise

    finally:
        if connection:
            connection.close()


# Retrieve historical readings
def get_history(limit=10):

    connection = None

    try:
        connection = sqlite3.connect(DB_PATH)

        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM system_logs
            ORDER BY id DESC
            LIMIT ?
        """, (limit,))

        records = cursor.fetchall()

        logger.info("Historical system readings retrieved")

        return records

    except sqlite3.Error:
        logger.exception("Failed to retrieve historical readings")
        raise

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":

    create_table()

    print("Database table is ready.")

    history = get_history(5)

    print("\nLATEST SYSTEM RECORDS")

    for record in history:
        print(record)
