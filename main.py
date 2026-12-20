"""Entry for make.fun: The Funniest One-Line Excuse for Forgetting a Birthday.

Prints the one-liner and writes it to /output/entry.txt.
"""

import os

LINE = (
    "Maya, I ordered your cake with 'Happy Birthday, Maja' on it, "
    "panicked, ate the evidence with two forks, and told the bakery, "
    "'She'll never know.' You knew by dessert."
)


def main():
    # Print exactly the entry line, nothing else.
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
