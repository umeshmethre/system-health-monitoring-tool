
from app.monitor import get_system_info
from app.alerts import generate_alerts
from app.database import create_table, save_reading
from app.logger import logger


def run_monitor():

    logger.info("System monitoring started")

    try:
        # Create database table
        create_table()
        logger.info("Database table checked successfully")

        # Collect system information
        data = get_system_info()

        cpu = data["cpu_usage"]
        ram = data["ram_usage"]
        disk = data["disk_usage"]

        logger.info(
            f"System readings collected: CPU={cpu}%, "
            f"RAM={ram}%, Disk={disk}%"
        )

        # Generate alerts
        alerts = generate_alerts(cpu, ram, disk)

        for alert in alerts:
            if alert["status"].upper() == "CRITICAL":
                logger.error(
                    f'{alert["resource"]} usage is critical: '
                    f'{alert["usage"]}%'
                )
            elif alert["status"].upper() == "WARNING":
                logger.warning(
                    f'{alert["resource"]} usage is high: '
                    f'{alert["usage"]}%'
                )

        # Save readings
        save_reading(cpu, ram, disk)
        logger.info("System readings saved to database")

        # Display report
        print("\nSYSTEM HEALTH MONITOR")
        print("---------------------")

        print("Computer:", data["computer_name"])
        print("Operating System:", data["operating_system"])

        print("\nRESOURCE STATUS")

        for alert in alerts:
            print(
                f'{alert["resource"]}: '
                f'{alert["usage"]}% - '
                f'{alert["status"]}'
            )

        print("\nMonitoring record saved successfully!")

        logger.info("System monitoring completed successfully")

    except Exception:
        logger.exception("System monitoring failed")


if __name__ == "__main__":
    run_monitor()
