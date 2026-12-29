
from app.monitor import get_system_info
from app.alerts import generate_alerts
from app.database import create_table, save_reading


def run_monitor():

    # Create database table
    create_table()

    # Collect system information
    data = get_system_info()

    cpu = data["cpu_usage"]
    ram = data["ram_usage"]
    disk = data["disk_usage"]

    # Generate alerts
    alerts = generate_alerts(cpu, ram, disk)

    # Save readings
    save_reading(cpu, ram, disk)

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


if __name__ == "__main__":
    run_monitor()
