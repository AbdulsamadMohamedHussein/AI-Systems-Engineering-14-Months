"""Reusable numerical data-processing functions."""

def normalize(values):
    if not values:
        raise ValueError("Values cannot be empty.")

    minimum = min(values)
    maximum = max(values)

    if minimum == maximum:
        return [0.0 for _ in values]

    return [
        (value - minimum) / (maximum - minimum)
        for value in values
    ]


def find_maximum(values):
    if not values:
        raise ValueError("Values cannot be empty.")

    return max(values)


def find_minimum(values):
    if not values:
        raise ValueError("Values cannot be empty.")

    return min(values)


def calculate_total(values):
    return sum(values)
