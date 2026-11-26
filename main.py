"""What the Elevator Would Say entry.

Writes a single one-line joke, spoken in a talking elevator's own voice,
to /output/entry.txt.
"""

import os

ENTRY = (
    "Weight limit exceeded. Don't look at me "
    "— I didn't eat the buffet, you did."
)


def main() -> None:
    # Gate: the entry must be 1-120 characters of non-whitespace text.
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise ValueError("entry does not satisfy the 1-120 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
