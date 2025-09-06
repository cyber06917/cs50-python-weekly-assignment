from plates import is_valid

def test_is_valid():
    assert is_valid("CS50") == True
    assert is_valid("CS05") == False
    assert is_valid("50CS") == False
    assert is_valid("CS50P") == False
    assert is_valid("C") == False
    assert is_valid("COMPSC") == True
    assert is_valid("COMPSCI") == False
    assert is_valid("COMP@I") == False
    assert is_valid("50") == False




