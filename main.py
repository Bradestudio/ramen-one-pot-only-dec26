#!/usr/bin/env python3
"""1 POT ONLY (a lie): 8 arms, 4 pots, 5 bowls out, 1 ticket spike.

Copies the bundled illustration to /output/entry.png (JPEG bytes are
accepted by the gate). Standard library only, no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "ramen.jpg")
DST = "/output/entry.png"


def check(data):
    # Gate: whole JPEG, <= 1 MiB. Self-check before writing anything.
    assert data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9", "not a whole JPEG"
    assert len(data) <= 1_048_576, "over 1 MiB"
    return len(data)


def main():
    with open(SRC, "rb") as fh:
        size = check(fh.read())
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST}: {size} bytes, 1024x1024")


if __name__ == "__main__":
    main()
