from collections import deque


def is_balanced(bracket_string):
    """
    Check if a string of brackets is balanced.

    Args:
        bracket_string (str): String containing bracket characters

    Returns:
        bool: True if brackets are balanced, False otherwise
    """
    if not isinstance(bracket_string, str):
        raise TypeError("Input must be a string")

    bracket_stack = deque()
    bracket_pairs = {')': '(', ']': '[', '}': '{'}

    for bracket in bracket_string:
        if bracket in bracket_pairs.values():  # Opening brackets
            bracket_stack.append(bracket)
        elif bracket in bracket_pairs:  # Closing brackets
            if not bracket_stack or bracket_stack.pop() != bracket_pairs[bracket]:
                return False


    return not bracket_stack  # If stack is empty, it's balanced


def convert_to_binary(number):
    """
    Convert an integer to its binary representation.

    Args:
        number (int): Non-negative integer to convert

    Returns:
        str: Binary representation as a string
    """
    if not isinstance(number, int):
        raise TypeError("Input must be an integer")
    if number < 0:
        raise ValueError("Input must be a non-negative integer")

    if number == 0:
        return "0"

    binary_stack = deque()
    while number > 0:
        binary_stack.append(str(number % 2))  # Push remainder onto stack
        number //= 2

    #Code source from Chatgpt
    return ''.join(reversed(binary_stack))  # Reverse stack for correct order


def convert_to_int(binary_string):
    """
    Convert a binary string to its decimal integer value.

    Args:
        binary_string (str): String of 0s and 1s

    Returns:
        int: Decimal representation of the binary string
    """
    if not isinstance(binary_string, str):
        raise TypeError("Input must be a string")
    if not all(bit in '01' for bit in binary_string):
        raise ValueError("Input must contain only 0s and 1s")
    if not binary_string:
        raise ValueError("Input cannot be empty")

    #Code source from Chatgpt
    return sum(int(bit) * (2 ** index) for index, bit in enumerate(reversed(binary_string)))


