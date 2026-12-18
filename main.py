"""One-line entry for the make.fun competition "One Line: The Fridge at Midnight"."""

import os

LINE = (
    "At midnight I open the fridge, inspect the same three items, "
    "close it, then reopen it in case the ketchup has finally made a decision."
)


def main() -> None:
    """Write the entry line to /output/entry.txt as UTF-8, with no trailing newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
