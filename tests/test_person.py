
import pytest
from datetime import datetime
from bshare import Person


def test_person_constructor():
    person = Person("Alex", "Manchester", "Liverpool",
                    datetime.strptime("09:00", "%H:%M"))

    assert person.name == "Alex"
    assert person.location == "Manchester"
    assert person.destination == "Liverpool"
    assert person.dep_time == datetime.strptime("09:00", "%H:%M")


def test_person_default_constructor():
    person = Person()

    assert person.name == ""
    assert person.location == ""
    assert person.destination == ""
    assert person.dep_time is None


def test_get_details_valid_input(monkeypatch):
    inputs = iter([
        "Alex",
        "Manchester",
        "Liverpool",
        "09:00"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    person = Person()
    person.get_details()

    assert person.name == "Alex"
    assert person.location == "Manchester"
    assert person.destination == "Liverpool"
    assert person.dep_time.strftime("%H:%M") == "09:00"


def test_get_details_invalid_time_then_valid(monkeypatch, capsys):
    inputs = iter([
        "Alex",
        "Manchester",
        "Liverpool",
        "25:90",
        "morning",
        "09:00"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    person = Person()
    person.get_details()

    assert person.dep_time.strftime("%H:%M") == "09:00"

    output = capsys.readouterr().out
    assert output.count("Invalid time!") == 2


def test_blank_fields_current_behaviour(monkeypatch):
    inputs = iter(["", "", "", "09:00"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    person = Person()
    person.get_details()

    # Current implementation accepts blank text fields.
    assert person.name == ""
    assert person.location == ""
    assert person.destination == ""
