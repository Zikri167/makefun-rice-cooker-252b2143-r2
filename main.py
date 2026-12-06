import os

ENTRY = "I keep watch: good bowls, fork-fluffed rice for guests; spoon in my pot at 1 a.m., lid eased up. I log only temperature."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
