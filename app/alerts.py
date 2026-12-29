
def check_resource(name, usage, warning_limit, critical_limit):

    if usage >= critical_limit:
        status = "Critical"

    elif usage >= warning_limit:
        status = "Warning"

    else:
        status = "Normal"

    return {
        "resource": name,
        "usage": usage,
        "status": status
    }


def generate_alerts(cpu, ram, disk):

    alerts = []

    alerts.append(
        check_resource("CPU", cpu, 70, 90)
    )

    alerts.append(
        check_resource("RAM", ram, 70, 90)
    )

    alerts.append(
        check_resource("Disk", disk, 80, 90)
    )

    return alerts