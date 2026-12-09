#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry program.

Writes one original office-life joke, exactly one sentence, to entry.txt
in the output directory ($MAKEFUN_OUTPUT_DIR, else /output).

Gate (from the kit's competition.yaml / RULES.txt): /output/entry.txt must be
UTF-8 text of 1 to 199 characters, not only whitespace. This program asserts
that shape — length, non-blank, and exactly one sentence — before it exits.
No network, no secrets, Python 3 stdlib only.
"""

import os
import sys

JOKE = (
    "Our manager asked us to 'take ownership' of the broken copier, "
    "so Greg signed a lease in the company's name and now the copier "
    "outranks him on the org chart."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = JOKE
    # --- Gate asserts (Lesson 1: assert the output shape in the program) ---
    assert isinstance(text, str), "joke must be text"
    assert 1 <= len(text) <= 199, f"length {len(text)} outside 1..199"
    assert text.strip(), "joke must not be only whitespace"
    # Exactly one sentence: a single terminal full stop, no other
    # sentence-ending punctuation anywhere in the text.
    terminators = sum(text.count(c) for c in ".!?")
    assert terminators == 1, f"expected exactly 1 sentence, found {terminators}"
    assert text.endswith("."), "joke must end with a full stop"

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Verify what was actually written, not just what we intended.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry.txt differs from the joke"
    assert 1 <= len(written) <= 199, f"written length {len(written)} outside 1..199"

    print(f"wrote {path}: {len(written)} characters")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Note on the joke: the setup is a real office ritual (a manager handing out
# "ownership" of a broken machine); the escalation is Greg taking the phrase
# literally and signing a lease; the kicker is the copier outranking him on
# the org chart — the machine, not the manager, got promoted.
