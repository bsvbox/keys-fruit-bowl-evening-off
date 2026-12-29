"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "We've turned that latch a thousand times without one thank-you, "
    "so since 6:12 we're in the fruit bowl with the lemons, taking the "
    "evening off you owe us."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
