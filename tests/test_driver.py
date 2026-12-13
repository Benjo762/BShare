
from datetime import datetime
from bshare import Driver


def test_driver_constructor():
    driver = Driver(
        "Alex",
        "Manchester",
        "Liverpool",
        datetime.strptime("09:10", "%H:%M"),
        "AB12 CDE"
    )

    assert driver.name == "Alex"
    assert driver.location == "Manchester"
    assert driver.destination == "Liverpool"
    assert driver.dep_time.strftime("%H:%M") == "09:10"
    assert driver.registration == "AB12 CDE"


def test_driver_default_constructor():
    driver = Driver()

    assert driver.name == ""
    assert driver.location == ""
    assert driver.destination == ""
    assert driver.dep_time is None
    assert driver.registration == ""


def test_driver_get_details(monkeypatch):
    inputs = iter([
        "Alex",
        "Manchester",
        "Liverpool",
        "09:10",
        "AB12 CDE"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    driver = Driver()
    driver.get_details()

    assert driver.name == "Alex"
    assert driver.registration == "AB12 CDE"
    assert driver.dep_time.strftime("%H:%M") == "09:10"
