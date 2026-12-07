#!/usr/bin/env python3
"""Write the entry: a one-line, at most 120-character review from a cat rating its human on food, doors, and 3am zoomies."""
import os

SENTENCE = "Two stars: food's always late, my laptop-bed is taken, the doors keep opening, and my 3am zoomies get complaints."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
