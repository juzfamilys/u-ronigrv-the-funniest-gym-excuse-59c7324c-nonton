#!/usr/bin/env python3
"""The funniest gym excuse, in exactly one sentence.

This entry is for "The Funniest Gym Excuse" on make.fun. The program
does one thing: write a single funny excuse, stored below as
GYM_EXCUSE, into ``entry.txt`` under the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` when the
variable is not set).

It uses nothing but the standard library. The sentence is written as
raw bytes with no trailing newline, so the file holds the excuse and
nothing else.
"""

from __future__ import annotations

import os
import sys

# The excuse: the workout clothes themselves asked for a rest day,
# and who am I to argue with the kit. 118 characters, one sentence.
GYM_EXCUSE = (
    "I skipped the gym because my workout clothes filed for a rest day, "
    "and honestly, I respect their boundaries more than my own."
)

# One line only works if it stays one line: the cap is 200 chars.
LIMIT = 200

FILE_NAME = "entry.txt"
DEFAULT_OUT = "/output"


class ExcuseError(Exception):
    """Raised when the excuse breaks an entry rule."""


def inspect(text: str) -> None:
    """Refuse any text that is not a single clean sentence.

    Checks, in order: non-empty, no stray space at either end, no
    hidden line break, within the character limit, and finishing with
    a full stop.
    """
    if not text:
        raise ExcuseError("the excuse is empty")
    if text.strip() != text:
        raise ExcuseError("the excuse has stray whitespace at an end")
    if "\n" in text or "\r" in text:
        raise ExcuseError("the excuse runs over more than one line")
    if len(text) > LIMIT:
        raise ExcuseError(
            f"the excuse is {len(text)} characters, over the {LIMIT} limit"
        )
    if text[-1] != ".":
        raise ExcuseError("the excuse does not end with a full stop")


def out_path() -> str:
    """Work out the entry.txt path, making the folder if needed."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUT
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, FILE_NAME)


def write_excuse(text: str, path: str) -> int:
    """Write the excuse, then read it back and compare byte for byte."""
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        back = handle.read()
    if back != data:
        raise ExcuseError("the file on disk is not the excuse written")
    inspect(back.decode("utf-8"))
    return len(data)


def main(argv: list[str]) -> int:
    if argv == ["--check"]:
        # Dry run: validate the excuse without writing anything.
        inspect(GYM_EXCUSE)
        print(f"excuse OK: {len(GYM_EXCUSE)} characters, one line, ends with a period")
        return 0
    if argv:
        raise ExcuseError(f"unexpected arguments: {' '.join(argv)}")
    inspect(GYM_EXCUSE)
    path = out_path()
    count = write_excuse(GYM_EXCUSE, path)
    print(f"{count} bytes written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
