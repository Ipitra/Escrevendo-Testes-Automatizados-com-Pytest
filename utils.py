def is_even(n):
    """Returns True if the number is even, otherwise False."""
    return n % 2 == 0

def greet(name):
    """Returns a greeting with the capitalized name."""
    if not name:
        return "Hello, visitor!"
    return f"Hello, {name.strip().capitalize()}!"

def divide(a, b):
    """Returns the division between two numbers."""
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b
