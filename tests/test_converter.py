import pytest
from decimal_binary import binary_to_decimal, decimal_to_binary


def test_decimal_to_binary() -> None:
    assert decimal_to_binary(10) == "1010"
    assert decimal_to_binary(255) == "11111111"


def test_binary_to_decimal() -> None:
    assert binary_to_decimal("1010") == 10
    assert binary_to_decimal("11111111") == 255


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError):
        decimal_to_binary("hello")


with pytest.raises(ValueError):
    binary_to_decimal("1021")  # Invalid binary string
