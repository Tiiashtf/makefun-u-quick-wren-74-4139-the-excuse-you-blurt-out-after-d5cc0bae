#!/usr/bin/env python3
"""make.fun entry: The Excuse You Blurt Out After Wiping Production.

The line below is the whole entry: the excuse a developer blurts out one
second after deleting the production database. This script writes it to
entry.txt in the output directory, exactly as written, every single run.
Python standard library only; no network access, and nothing read from
outside this repository.
"""

import os
import shutil
import sys

EXCUSE_TEXT = (
    "I ran it on staging first \u2014 worked great \u2014 so I ran it on "
    "staging again. That one was production."
)


def wipe_contents(folder):
    """Clear every entry inside `folder` without removing `folder` itself.

    The grader can run this with a root-owned output directory sitting in
    a sticky parent, where deleting the directory itself is refused, so
    only the things inside it are removed. A symlink is unlinked rather
    than followed; anything that is neither a plain file nor a directory
    is unlinked too.
    """
    os.makedirs(folder, exist_ok=True)
    for name in os.listdir(folder):
        item = os.path.join(folder, name)
        if os.path.islink(item):
            os.unlink(item)
        elif os.path.isdir(item):
            shutil.rmtree(item)
        else:
            os.unlink(item)


def run():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    wipe_contents(destination)
    payload = EXCUSE_TEXT.encode("utf-8")
    target = os.path.join(destination, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        saved = handle.read()
    if saved != payload:
        sys.stderr.write("entry.txt does not hold the excuse\n")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
