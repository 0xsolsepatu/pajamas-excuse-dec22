"""Write one excuse for wearing pajamas all day."""

import os

EXCUSE = (
    "I tried real pants at 8 a.m., but my pajamas followed me "
    "around looking betrayed, and honestly I respect that kind of commitment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
