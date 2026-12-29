from app.alerts import generate_alerts


def test_normal_usage():

    results = generate_alerts(40, 50, 30)

    assert results[0]["status"] == "Normal"
    assert results[1]["status"] == "Normal"
    assert results[2]["status"] == "Normal"


def test_warning_usage():

    results = generate_alerts(75, 50, 30)

    assert results[0]["status"] == "Warning"


def test_critical_usage():

    results = generate_alerts(95, 50, 30)

    assert results[0]["status"] == "Critical"


def test_disk_warning():

    results = generate_alerts(40, 50, 85)

    assert results[2]["status"] == "Warning"


def test_disk_critical():

    results = generate_alerts(40, 50, 95)

    assert results[2]["status"] == "Critical"