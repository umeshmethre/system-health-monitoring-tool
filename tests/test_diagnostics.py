
from unittest.mock import patch
from types import SimpleNamespace

from app.diagnostics import (
    check_system_health,
    check_database_health,
    run_diagnostics
)


def test_check_system_health():
    with patch(
        "app.diagnostics.psutil.cpu_percent",
        return_value=40
    ), patch(
        "app.diagnostics.psutil.virtual_memory",
        return_value=SimpleNamespace(percent=50)
    ), patch(
        "app.diagnostics.psutil.disk_usage",
        return_value=SimpleNamespace(percent=30)
    ):

        result = check_system_health()

    assert result["cpu_usage"] == 40
    assert result["ram_usage"] == 50
    assert result["disk_usage"] == 30
    assert "alerts" in result


def test_check_database_health():
    result = check_database_health()

    assert result["status"] == "Healthy"


def test_run_diagnostics():
    result = run_diagnostics()

    assert "application" in result
    assert "system" in result
    assert "database" in result


def test_overall_status_healthy():
    with patch(
        "app.diagnostics.check_system_health",
        return_value={
            "cpu_usage": 30,
            "ram_usage": 40,
            "disk_usage": 50,
            "alerts": [
                {"resource": "CPU", "usage": 30, "status": "Normal"},
                {"resource": "RAM", "usage": 40, "status": "Normal"},
                {"resource": "Disk", "usage": 50, "status": "Normal"}
            ]
        }
    ), patch(
        "app.diagnostics.check_database_health",
        return_value={"status": "Healthy", "message": "Connected"}
    ):
        result = run_diagnostics()

    assert result["application"]["status"] == "Healthy"


def test_overall_status_warning():
    with patch(
        "app.diagnostics.check_system_health",
        return_value={
            "cpu_usage": 75,
            "ram_usage": 40,
            "disk_usage": 50,
            "alerts": [
                {"resource": "CPU", "usage": 75, "status": "Warning"},
                {"resource": "RAM", "usage": 40, "status": "Normal"},
                {"resource": "Disk", "usage": 50, "status": "Normal"}
            ]
        }
    ), patch(
        "app.diagnostics.check_database_health",
        return_value={"status": "Healthy", "message": "Connected"}
    ):
        result = run_diagnostics()

    assert result["application"]["status"] == "Warning"


def test_overall_status_critical():
    with patch(
        "app.diagnostics.check_system_health",
        return_value={
            "cpu_usage": 95,
            "ram_usage": 40,
            "disk_usage": 50,
            "alerts": [
                {"resource": "CPU", "usage": 95, "status": "Critical"},
                {"resource": "RAM", "usage": 40, "status": "Normal"},
                {"resource": "Disk", "usage": 50, "status": "Normal"}
            ]
        }
    ), patch(
        "app.diagnostics.check_database_health",
        return_value={"status": "Healthy", "message": "Connected"}
    ):
        result = run_diagnostics()

    assert result["application"]["status"] == "Critical"


def test_overall_status_critical_when_database_fails():
    with patch(
        "app.diagnostics.check_system_health",
        return_value={
            "cpu_usage": 30,
            "ram_usage": 40,
            "disk_usage": 50,
            "alerts": [
                {"resource": "CPU", "usage": 30, "status": "Normal"},
                {"resource": "RAM", "usage": 40, "status": "Normal"},
                {"resource": "Disk", "usage": 50, "status": "Normal"}
            ]
        }
    ), patch(
        "app.diagnostics.check_database_health",
        return_value={
            "status": "Critical",
            "message": "Database connection failed"
        }
    ):
        result = run_diagnostics()

    assert result["application"]["status"] == "Critical"
