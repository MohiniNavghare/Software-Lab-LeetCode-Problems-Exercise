def parse_positive_int(raw_input):
    """Parse a string and return a non-negative integer.

    Args:
        raw_input (str): The raw user input string.

    Returns:
        int: The parsed non-negative integer.

    Raises:
        ValueError: If the input is empty, contains non-digit characters, or is negative.
    """
    cleaned = raw_input.strip()
    if not cleaned:
        raise ValueError("empty input")
    if not cleaned.isdigit():
        raise ValueError("invalid characters")
    return int(cleaned)


def factorial(n):
    """Compute the factorial of a non-negative integer.

    Args:
        n (int): A non-negative integer.

    Returns:
        int: n! (n factorial).
    """
    result = 1
    for value in range(2, n + 1):
        result *= value
    return result


def main():
    """Prompt the user for a number and print its factorial or an error message."""
    try:
        raw = input("Enter a number: ")
        number = parse_positive_int(raw)
    except ValueError:
        print("Invalid input")
        return

    print("Factorial of", number, "is", factorial(number))


if __name__ == "__main__":
    main()
