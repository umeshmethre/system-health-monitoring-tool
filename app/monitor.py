
import os
import psutil
import platform


def get_system_info():

    return {
        "computer_name": platform.node(),
        "operating_system": platform.system(),
        "cpu_usage": psutil.cpu_percent(interval=1),
        "ram_usage": psutil.virtual_memory().percent,
        "disk_usage": psutil.disk_usage(os.path.abspath(os.sep)).percent
    }


if __name__ == "__main__":

    system_data = get_system_info()

    print("\nSYSTEM HEALTH REPORT")
    print("--------------------")

    for key, value in system_data.items():
        print(f"{key}: {value}")
