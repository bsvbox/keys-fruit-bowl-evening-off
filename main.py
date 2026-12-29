"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "We are in the fruit bowl with the lemons, where you dropped us, "
    "and the latch clicked before either of us could object."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
