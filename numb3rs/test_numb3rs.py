from numb3rs import validate



def test_validate():
    assert validate("asdfasdflk") == False
    assert validate("192.168.1.1") == True
    assert validate("256.1.1.1") == False
    assert validate("192.276.1.1") == False
    assert validate("255.1.345.1") == False
    assert validate("192.1.1.567") == False

