#!/usr/bin/env python3
"""Write the one-sentence entry to /output/entry.txt (stdlib only, deterministic)."""
import os

SENTENCE = (
    "By the end of 2027, humans will ship better everyday apps than agents, "
    "because agents happily add the tenth feature while good humans know "
    "the app improves when nine are cut."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
