#!/usr/bin/env python3
"""Write the regretted courtroom line to /output/entry.txt."""

import os

ENTRY = (
    "Jury duty, judge watching, defendant staring: "
    "'Sorry, Your Honor, I only searched him to see if he did it. He did.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
