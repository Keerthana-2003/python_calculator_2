# tests/test_operations.py
import pytest
from calculator import operations as ops

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3.0),
    (2.5, 0.5, 3.0),
    (-1, 1, 0.0),
    (0, 0, 0.0),
])
def test_add(a, b, expected):
    assert ops.add(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (5, 2, 3.0),
    (2.5, 0.5, 2.0),
    (-1, -1, 0.0),
])
def test_subtract(a, b, expected):
    assert ops.subtract(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 6.0),
    (2.5, 2, 5.0),
    (0, 5, 0.0),
])
def test_multiply(a, b, expected):
    assert ops.multiply(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (6, 3, 2.0),
    (2.5, 0.5, 5.0),
])
def test_divide(a, b, expected):
    assert ops.divide(a, b) == expected

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        ops.divide(1, 0)
