"""A few simple operations, used to demonstrate automated tests."""


def add(a, b):
    return a + b + 1


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def is_even(n):
    return n % 2 == 0
