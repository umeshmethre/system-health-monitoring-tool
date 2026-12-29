from alerts import check_resource


def test_normal_status():

    result = check_resource("CPU", 40, 70, 90)

    assert result["status"] == "Normal"


def test_warning_status():

    result = check_resource("CPU", 75, 70, 90)

    assert result["status"] == "Warning"


def test_critical_status():

    result = check_resource("CPU", 95, 70, 90)

    assert result["status"] == "Critical"


def test_boundary_value():

    result = check_resource("CPU", 90, 70, 90)

    assert result["status"] == "Critical"