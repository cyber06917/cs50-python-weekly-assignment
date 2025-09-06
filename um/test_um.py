import pytest
from um import count


def test_count():
    assert count("yummy tummy") == 0
    assert count("UM YUMMY") == 1
