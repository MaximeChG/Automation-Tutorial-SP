import pytest


def add_two_numbers(num1, num2):
    return num1 + num2

@pytest.mark.math
def test_small_numbers():
    assert add_two_numbers(1, 2) == 3

@pytest.mark.math
def test_large_numbers():
    assert add_two_numbers(1234, 3000) == 4234
