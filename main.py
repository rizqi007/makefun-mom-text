"""Print the funniest first text message from a mom learning to text."""

import os

ENTRY = (
    "DON'T tell your brother his girlfriend eats like a raccoon at a "
    "wedding. Love, Mom — wait, is this the family chat?"
)


def main() -> None:
    """Write the entry to /output/entry.txt when available, else print it."""
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    else:
        print(ENTRY)


if __name__ == "__main__":
    main()
