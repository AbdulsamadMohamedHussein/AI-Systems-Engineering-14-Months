"""Demonstration of importing custom modules."""

from day_06_modules_demo.math_tools import add, calculate_average
from day_06_modules_demo.text_tools import count_words, clean_text
from day_06_modules_demo.data_tools import normalize


def main():
    print("CUSTOM PACKAGE DEMONSTRATION")

    print("Addition:", add(10, 20))

    scores = [70, 80, 90, 100]

    print("Average:", calculate_average(scores))

    sentence = "  Python Modules Are Powerful  "

    print("Word count:", count_words(sentence))
    print("Clean text:", clean_text(sentence))

    print("Normalized data:", normalize(scores))


if __name__ == "__main__":
    main()
