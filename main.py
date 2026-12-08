"""Emit the BTC Tomorrow call.

Reads the bundled call text, checks it against the hash recorded when it
was written, runs the competition gate on it, and drops it into the output
directory the grader points at. Standard library only.
"""

import hashlib
import os
import shutil
import sys

# Hash of entry.txt as written by its author; the program refuses to ship
# anything else, so a stray edit to the bundled text can never go out.
EXPECTED_HASH = "aff122de39673ed490e32bd46793d5374261f884974cbb7334d26d9c769a8806"

MIN_CHARS = 1
MAX_CHARS = 400


def here():
    """Folder holding this script (and therefore the bundled entry)."""
    return os.path.dirname(os.path.abspath(__file__))


def load_call():
    """Return the bundled call text after proving it is untouched."""
    path = os.path.join(here(), "entry.txt")
    with open(path, "rb") as handle:
        raw = handle.read()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_HASH:
        raise SystemExit(
            "entry.txt hash mismatch: got %s, want %s" % (digest, EXPECTED_HASH)
        )
    return raw.decode("utf-8")


def passes_gate(text):
    """The sealed scorer wants 1-400 characters of non-blank text."""
    return MIN_CHARS <= len(text) <= MAX_CHARS and text.strip() != ""


def publish(text):
    """Write the call to the grader's output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(target, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != EXPECTED_HASH:
        raise SystemExit("copied entry.txt failed its re-read check")
    return target


def main():
    call = load_call()
    if not passes_gate(call):
        raise SystemExit(
            "entry.txt fails the gate: %d characters" % len(call)
        )
    target = publish(call)
    print("wrote %s (%d characters)" % (target, len(call)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
