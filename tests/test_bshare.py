
import pytest
from datetime import datetime
from bshare import BShare, Driver, Rider


def make_time(value):
    return datetime.strptime(value, "%H:%M")


def create_driver(
    name="Alex",
    location="Manchester",
    destination="Liverpool",
    time="09:10",
    registration="AB12 CDE"
):
    return Driver(
        name,
        location,
        destination,
        make_time(time),
        registration
    )


def create_rider(
    name="Sam",
    location="Manchester",
    destination="Liverpool",
    time="09:00"
):
    return Rider(
        name,
        location,
        destination,
        make_time(time)
    )


def test_add_driver():
    app = BShare()
    driver = create_driver()

    app.add_driver(driver)

    assert len(app.drivers) == 1
    assert app.drivers[0] is driver


def test_add_rider():
    app = BShare()
    rider = create_rider()

    app.add_rider(rider)

    assert len(app.riders) == 1
    assert app.riders[0] is rider


# NORMAL AND BOUNDARY TESTS

@pytest.mark.parametrize("driver_time", [
    "09:00",  # Exact same time
    "09:05",  # 5 minutes
    "09:10",  # 10 minutes
    "09:15"   # Exact 15-minute boundary
])
def test_valid_time_matches(driver_time, capsys):
    app = BShare()

    app.add_rider(create_rider())
    app.add_driver(create_driver(time=driver_time))

    app.find_match()

    output = capsys.readouterr().out

    assert "Driver: Alex" in output
    assert "Vehicle: AB12 CDE" in output


# EXTREME TEST: JUST OUTSIDE THE LIMIT

def test_16_minute_difference_no_match(capsys):
    app = BShare()

    app.add_rider(create_rider(time="09:00"))
    app.add_driver(create_driver(time="09:16"))

    app.find_match()

    output = capsys.readouterr().out

    assert "No match found" in output
    assert "Driver: Alex" not in output


# NEGATIVE TEST: DIFFERENT DESTINATION

def test_different_destination_no_match(capsys):
    app = BShare()

    app.add_rider(create_rider(destination="Manchester"))

    app.add_driver(
        create_driver(destination="Salford", time="09:05")
    )

    app.find_match()

    output = capsys.readouterr().out

    assert "No match found" in output


# NEGATIVE TEST: NO SUITABLE DRIVER

def test_no_suitable_driver(capsys):
    app = BShare()

    app.add_rider(create_rider())

    app.add_driver(
        create_driver(
            name="Driver 1",
            destination="Salford",
            time="09:05"
        )
    )

    app.add_driver(
        create_driver(
            name="Driver 2",
            destination="Liverpool",
            time="09:30"
        )
    )

    app.find_match()

    output = capsys.readouterr().out

    assert "No match found" in output


# SCENARIO: MULTIPLE DRIVERS

def test_second_driver_matches(capsys):
    app = BShare()

    app.add_rider(create_rider())

    app.add_driver(
        create_driver(
            name="Driver 1",
            destination="Salford",
            time="09:05"
        )
    )

    app.add_driver(
        create_driver(
            name="Driver 2",
            destination="Liverpool",
            time="09:12"
        )
    )

    app.find_match()

    output = capsys.readouterr().out

    assert "Driver: Driver 2" in output
    assert "Driver: Driver 1" not in output


# SCENARIO: DRIVER LEAVES EARLIER

def test_driver_leaves_before_rider(capsys):
    app = BShare()

    app.add_rider(create_rider(time="09:10"))
    app.add_driver(create_driver(time="09:00"))

    app.find_match()

    output = capsys.readouterr().out

    assert "Driver: Alex" in output


# OUTPUT COMPLETENESS

def test_match_output_contains_all_required_details(capsys):
    app = BShare()

    app.add_rider(
        create_rider(
            name="Sam",
            time="09:00"
        )
    )

    app.add_driver(
        create_driver(
            name="Alex",
            time="09:10",
            registration="AB12 CDE"
        )
    )

    app.find_match()

    output = capsys.readouterr().out

    assert "Driver: Alex" in output
    assert "Vehicle: AB12 CDE" in output
    assert "Rider: Sam" in output
    assert "Meeting location: Manchester" in output
    assert "Destination: Liverpool" in output
    assert "Driver departure: 09:10" in output
    assert "Rider departure: 09:00" in output


# CASE-INSENSITIVE MATCHING

def test_location_and_destination_case_insensitive(capsys):
    app = BShare()

    app.add_rider(
        create_rider(
            location="MANCHESTER",
            destination="LIVERPOOL"
        )
    )

    app.add_driver(
        create_driver(
            location="manchester",
            destination="liverpool"
        )
    )

    app.find_match()

    output = capsys.readouterr().out

    assert "Driver: Alex" in output
