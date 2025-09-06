from twttr import shorten
import pytest


def test_shorten():
    assert shorten("lalit kumar") == "llt kmr"
    assert shorten("LALIT KUMAR") == "LLT KMR"
    assert shorten("17") == "17"
    assert shorten("hay it's me!") == "hy t's m!"



