"""Funniest Robot Vacuum Dating Bio - make.fun entry.

Writes one dating-app bio (124 characters, within the 160-char gate)
to /output/entry.txt. Python standard library only.
"""

import os

BIO = (
    "Professional crumb collector, dust-bunny chaser, docked by 9. "
    "Swipe right, I only ate one sock, and honestly, it started it."
)


def main():
    assert 1 <= len(BIO) <= 160, "bio must be 1-160 characters"
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(BIO + "\n")


if __name__ == "__main__":
    main()
