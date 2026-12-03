"""Reusable mathematical functions."""

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")

    return a / b


def calculate_average(values):
    if not values:
        raise ValueError("Values cannot be empty.")

    return sum(values) / len(values)
