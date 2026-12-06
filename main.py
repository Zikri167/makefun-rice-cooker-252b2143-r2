#!/usr/bin/env python3
import os

ENTRY = "I fluff rice into good bowls for your guests; at 1 a.m. you lift my lid slowly, spoon from my pot, and I saw nothing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
