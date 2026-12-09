"""The Funniest Lazy One-Liner entry.

Writes exactly one lazy joke to /output/entry.txt.
The gate allows 1 to 200 UTF-8 characters and rejects text that is
only white space, so the line below is kept as a single line with
no trailing newline added by this program.
"""

from pathlib import Path


# Three candidate directions were weighed before choosing this one:
# a watch-and-fridge pairing, outsourced subscriptions, and a map of
# places where standing is refused. The watch-and-fridge version won
# because its two concrete receipts land in a verdict that reframes
# both tiny non-events as a full day's accomplishments.
JOKE = (
    "My watch praised me for standing, my fridge beeped at me for "
    "staring into it — so I logged one as exercise, the other as "
    "cooking. Busy day."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged if it satisfies the entry gate."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    # Encoding here proves the text can be written as UTF-8 and
    # catches any stray surrogate before the file is touched.
    line.encode("utf-8")
    return line


def main() -> None:
    """Write the chosen one-liner to the grader's output file."""
    line = validate(JOKE)
    # Only the file inside /output is written. The directory itself
    # is provided by the grader and is never created, removed, or
    # given new permissions by this program.
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
