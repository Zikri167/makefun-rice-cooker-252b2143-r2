"""Rice cooker entry writer."""

import os

ENTRY = "For years: you serve guests fork-fluffed rice, good bowls; at 1 a.m. you eat from my pot, spoon only. I saw nothing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
