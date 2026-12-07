#!/usr/bin/env python3
# One line: the honest review my cat would give me as its human:
import os

SENTENCE = "Two stars: food's late, my laptop-bed is always taken, doors keep opening, and the 3am zoomies get complaints."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
