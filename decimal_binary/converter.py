def decimal_to_binary(number: int) -> str:
    if not isinstance(number, int):
        raise ValueError("Input must be an integer")
    return bin(number)[2:]  # Remove the "0b" prefix


def binary_to_decimal(binary_str: str) -> int:
    if not all(char in "01" for char in binary_str):
        raise ValueError("Input must be a binary string")
    return int(binary_str, 2)
