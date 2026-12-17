"""Writes one line spoken by a pillow defending itself, up to 160 characters."""

import os

LINE = ("In my defense, Your Honor, he set three alarms and negotiated "
        "with all of them like I was the snooze button's lawyer.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 160, "the entry must fit the 160-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
