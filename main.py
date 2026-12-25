"""Write the suitcase's one line to /output/entry.txt."""

import os

LINE = (
    "You tied a red ribbon on me so you'd spot me instantly, then watched "
    "me do three laps of the carousel while you checked your phone."
)


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
