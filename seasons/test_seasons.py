from seasons import validate_dob_format


def test_validate_dob_format():
    # Invalid inputs
    assert validate_dob_format("asdfasdfl") == "Invalid date"  # Random string
    assert validate_dob_format("February 6th, 1998") == "Invalid date"  # Incorrect format
    assert validate_dob_format("1997/01/17") == "Invalid date"  # Incorrect separator
    assert validate_dob_format("1997-13-17") == "Invalid date"  # Invalid month
    assert validate_dob_format("1997-01-32") == "Invalid date"  # Invalid day
    assert validate_dob_format("1997-00-17") == "Invalid date"  # Invalid month (00)
    assert validate_dob_format("1997-01-00") == "Invalid date"  # Invalid day (00)


