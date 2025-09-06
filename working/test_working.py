from working import convert
import pytest

def test_convert():
    assert convert("12 PM to 3 PM") == "12:00 to 15:00"
    assert convert("12 AM to 12 PM") == "00:00 to 12:00"
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:05 AM to 5:15 PM") == "09:05 to 17:15"
    assert convert("11:59 PM to 12:01 AM") == "23:59 to 00:01"

    with pytest.raises(ValueError):
        convert("9 AM - 5 PM")
    with pytest.raises(ValueError):
        convert("9 AM 5 PM")
    with pytest.raises(ValueError):
        convert("14 AM to 13 AM")
