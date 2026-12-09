#!/usr/bin/env python3
"""Write the one regretted line, with its room, to /output/entry.txt."""

import os

ENTRY = "Sister's wedding, mic live, 200 guests quiet: 'Wait — sorry, which one of you is getting married?'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
