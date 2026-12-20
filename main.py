"""Entry for make.fun: The Funniest One-Line Excuse for Forgetting a Birthday.

Prints the one-liner and writes it to /output/entry.txt.
"""

import os

LINE = (
    "Maya, I ordered your cake with 'Happy Birthday, Maja' on it, "
    "panicked, ate the evidence with two forks, and told the bakery, "
    "'She'll never know.' You knew by dessert."
)


def validate_line(text):
    """Check that the excuse fits the bounty's length gate.

    The brief allows a single line somewhere between one and two
    hundred characters, so anything empty or overlong would be
    rejected before a judge ever saw it.  Raising here turns that
    silent failure into an obvious local error instead, which is
    much easier to catch while testing before a submission.
    """
    # An excuse made only of spaces would technically have length,
    # but it says nothing, so treat blank text as invalid too.
    if not text.strip():
        raise ValueError("entry line must not be blank")
    # Count the characters exactly as the gate would count them,
    # including punctuation and the spaces between words.
    length = len(text)
    if length < 1 or length > 200:
        raise ValueError(
            f"entry line is {length} characters; gate allows 1-200"
        )
    # Returning the length lets callers log or assert on it later
    # without having to measure the string a second time.
    return length


def main():
    # Validate first, so a bad line never reaches stdout or disk.
    validate_line(LINE)
    # Print exactly the entry line, nothing else.
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
