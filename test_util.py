import pytest

from utils import divide, greet, is_even


def test_is_even_with_even_numbers():
    assert is_even(4) is True
    assert is_even(0) is True
    assert is_even(-2) is True
    assert is_even(100) is True


def test_is_even_with_odd_numbers():
    assert is_even(7) is False
    assert is_even(-3) is False
    assert is_even(1) is False


def test_greet_with_name():
    assert greet("isabela") == "Hello, Isabela!"
    assert greet("  maria  ") == "Hello, Maria!"
    assert greet("JOAO") == "Hello, Joao!"


def test_greet_without_name():
    assert greet("") == "Hello, visitor!"
    assert greet(None) == "Hello, visitor!"


def test_divide_with_valid_values():
    assert divide(10, 2) == 5
    assert divide(7.5, 2.5) == 3
    assert divide(-9, 3) == -3
    assert divide(1, 3) == pytest.approx(0.3333333333, rel=1e-6)


def test_divide_by_zero_raises_value_error():
    with pytest.raises(ValueError) as exc_info:
        divide(10, 0)
    assert str(exc_info.value) == "Division by zero is not allowed."

    with pytest.raises(ValueError):
        divide(0, 0)
