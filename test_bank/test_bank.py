from bank import value


def test_value():
    assert value("h") == 20
    assert value("hello") == 0
    assert value("H") == 20
    assert value("hello there") == 0

