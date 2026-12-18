import os

LINE = (
    "At midnight I open the fridge, inspect the same three items, close it, "
    "then reopen it in case the ketchup has finally made a decision."
)


def main() -> None:
    """Write the one-line entry to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
