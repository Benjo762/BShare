
from bshare import main


def test_main_exit(capsys, monkeypatch):
    inputs = iter(["4"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    output = capsys.readouterr().out

    assert "WELCOME TO BSHARE" in output
    assert "Thank you for using BShare!" in output


def test_main_invalid_menu_selection(capsys, monkeypatch):
    inputs = iter(["9", "4"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    output = capsys.readouterr().out

    assert "Invalid selection. Please try again." in output
    assert "Thank you for using BShare!" in output


def test_main_register_driver_and_rider(capsys, monkeypatch):
    inputs = iter([
        # Register driver
        "1",
        "Alex",
        "Manchester",
        "Liverpool",
        "09:10",
        "AB12 CDE",

        # Register rider
        "2",
        "Sam",
        "Manchester",
        "Liverpool",
        "09:00",

        # Find matches
        "3",

        # Exit
        "4"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    output = capsys.readouterr().out

    assert "Driver registered!" in output
    assert "Rider registered!" in output
    assert "Driver: Alex" in output
    assert "Vehicle: AB12 CDE" in output
    assert "Rider: Sam" in output


def test_main_invalid_time_then_retry(capsys, monkeypatch):
    inputs = iter([
        "2",
        "Sam",
        "Manchester",
        "Liverpool",
        "25:90",
        "09:00",
        "4"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    output = capsys.readouterr().out

    assert "Invalid time!" in output
    assert "Rider registered!" in output
