"""
Basic calculator functions.
"""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    return a - b


if __name__ == "__main__":
    print("Running calculator.py")
    print(f"__name__ = {__name__}")

    print("5 + 3 =", add(5, 3))
    print("5 - 3 =", subtract(5, 3))