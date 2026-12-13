
from datetime import datetime
from bshare import Rider


def test_rider_constructor():
    rider = Rider(
        "Sam",
        "Manchester",
        "Liverpool",
        datetime.strptime("09:00", "%H:%M")
    )

    assert rider.name == "Sam"
    assert rider.location == "Manchester"
    assert rider.destination == "Liverpool"
    assert rider.dep_time.strftime("%H:%M") == "09:00"


def test_rider_default_constructor():
    rider = Rider()

    assert rider.name == ""
    assert rider.location == ""
    assert rider.destination == ""
    assert rider.dep_time is None
