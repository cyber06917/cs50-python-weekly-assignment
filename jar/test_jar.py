from jar import Jar

def test_init():
    jar = Jar(10)
    assert jar.size == 0
    assert jar.capacity == 10

def test_deposit():
    jar = Jar(10)
    jar.deposit(5)
    assert jar.size == 5
    assert str(jar) == "🍪🍪🍪🍪🍪"

def test_withdraw():
    jar = Jar(10)
    jar.deposit(5)
    jar.withdraw(2)
    assert jar.size == 3
    assert str(jar) == "🍪🍪🍪"

def test_str():
    jar = Jar(10)
    jar.deposit(3)
    assert str(jar) == "🍪🍪🍪"
