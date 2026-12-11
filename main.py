#!/usr/bin/env python3
"""Write the one-sentence entry to /output/entry.txt (stdlib only, deterministic, 0644)."""
import os

SENTENCE = (
    "By the end of 2027, humans will ship better everyday apps than agents, "
    "because agents happily add the tenth feature while good humans know "
    "the app improves when nine are cut."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
