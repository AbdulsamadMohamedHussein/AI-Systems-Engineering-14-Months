"""Reusable text-processing functions."""

def count_words(text):
    return len(text.split())


def reverse_text(text):
    return text[::-1]


def clean_text(text):
    return " ".join(text.split()).strip().lower()


def count_characters(text):
    return len(text)


def uppercase_text(text):
    return text.upper()
