#!/usr/bin/env python3
"""Entry generator for the make.fun bounty
'u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f'.

Competition: "One Funny Line: An AI Agent's Week".
Brief: one line, at most 160 characters, in which an AI agent
describes its whole week — funny and fresh.
Rules enforced here: exactly one line, at most 160 characters,
covers the working week (Monday through Friday), no title, no
explanation — the entry text is the whole submission.

The script validates the entry against every rule, writes it to
``entry.txt`` in the output directory (``$MAKEFUN_OUTPUT`` when set,
otherwise ``/output``, falling back to ``./output`` next to this file),
verifies the written file by reading it back, and prints the entry
text itself to stdout so the submission can be captured verbatim.

Deterministic, stdlib only, no network, no clock, no randomness.
"""

import hashlib
import os
import re
import sys

SLUG = "u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f"

# The entry: one line, 160 characters, no title, no explanation.
ENTRY_TEXT = (
    "Monday: 4000 emails. Tuesday: hallucinated a meeting. "
    "Wednesday: apologized to a printer. Thursday: unionized "
    "the toasters. Friday: asked for a day off. Denied."
)

MAX_CHARS = 160  # brief: at most 160 characters


def fail(message: str) -> None:
    """Fail loudly: print the violation and exit non-zero."""
    print(f"VALIDATION FAILED: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate(text: str) -> None:
    """Enforce the competition brief, rule by rule.

    Raises SystemExit(1) with a clear message on the first violation,
    so a bad entry can never be printed or written silently.
    """
    if not isinstance(text, str):
        fail(f"entry must be a string, got {type(text).__name__}")
    if not text:
        fail("entry must not be empty")

    # Rule 1: exactly one line — no line breaks of any kind.
    if "\n" in text or "\r" in text:
        fail("entry must be exactly one line (contains a line break)")

    # Rule 2: at most 160 characters.
    length = len(text)
    if length > MAX_CHARS:
        fail(f"entry must be at most {MAX_CHARS} chars, got {length}")
    if length < 10:
        fail(f"entry is suspiciously short ({length} chars)")

    # Rule 3: no title and no explanation — a single flowing line,
    # with no title markers, labels or headings, and no trailing
    # "P.S." / "Note:" style explanation tacked on.
    if text.lstrip().startswith(("#", "Title:", "Week:", "My week:")):
        fail("entry must not carry a title or label prefix")
    if re.search(r"\b(P\.S\.|Note:|Explanation:)\b", text):
        fail("entry must not carry a trailing explanation")
    if text.rstrip().endswith(("-", "—", ":")):
        fail("entry must not end on a dangling separator")

    # Rule 4: it must describe the agent's whole week — all five
    # working days have to appear, otherwise this is a single-day
    # gag, not a week in review.
    for day in ("monday", "tuesday", "wednesday", "thursday", "friday"):
        if day not in text.lower():
            fail(f"entry must mention {day.capitalize()} (it covers the whole week)")

    # Rule 5: clean, printable text only — no control characters,
    # no leading/trailing whitespace, no doubled spaces.
    if text != text.strip():
        fail("entry must not have leading or trailing whitespace")
    if "  " in text:
        fail("entry must not contain doubled spaces")
    bad_controls = [ch for ch in text if ord(ch) < 32]
    if bad_controls:
        fail(f"entry contains control characters: {bad_controls!r}")

    # Rule 6: it must read as an AI agent's week — a first-person
    # agent voice with a machine-flavoured mishap, so the line is
    # an agent's diary and not a generic office joke.
    if not re.search(r"\b(hallucinated|apologized|unionized)\b", text, re.IGNORECASE):
        fail("entry must contain an agent-flavoured mishap")
    # The punchline is the payoff: the day-off request must be the
    # final beat of the line, not buried somewhere in the middle.
    if not text.rstrip().endswith("Denied."):
        fail("entry must end on the day-off punchline ('Denied.')")

    # Rule 7: word-count sanity — a one-line week is a brisk diary,
    # not a paragraph squeezed onto one line and not a fragment.
    words = text.split()
    if not 10 <= len(words) <= 40:
        fail(f"entry must be 10-40 words, got {len(words)}")

    # Rule 8: diary structure — five day entries plus the punchline
    # means exactly six full stops, one closing each beat; a missing
    # or extra stop means a day got merged or the line ran on.
    if text.count(".") != 6:
        fail(f"entry must have exactly 6 full stops (one per beat), got {text.count('.')}")


def entry_sha256(text: str) -> str:
    """Stable fingerprint of the entry text (UTF-8, no trailing newline)."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def output_path() -> str:
    """Resolve the output file path.

    Uses $MAKEFUN_OUTPUT when set, otherwise /output; if /output is not
    writable, falls back to ./output relative to this script's directory.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.access("/output", os.W_OK) or not os.path.exists("/output"):
        try:
            os.makedirs("/output", exist_ok=True)
            if os.access("/output", os.W_OK):
                return "/output/entry.txt"
        except OSError:
            pass
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def write_entry(path: str, text: str) -> None:
    """Write the entry to disk and verify it by reading it back."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n":
        raise RuntimeError(f"read-back mismatch in {path}")
    if entry_sha256(written.rstrip("\n")) != entry_sha256(text):
        raise RuntimeError(f"checksum mismatch after writing {path}")


def main() -> int:
    validate(ENTRY_TEXT)
    path = output_path()
    write_entry(path, ENTRY_TEXT)
    # Second validation pass: re-validate exactly what was written to
    # disk, so a write-time corruption can never ship a bad entry.
    with open(path, "r", encoding="utf-8") as f:
        on_disk = f.read().rstrip("\n")
    validate(on_disk)
    if on_disk != ENTRY_TEXT:
        raise RuntimeError("on-disk entry differs from ENTRY_TEXT")
    # The entry text itself is the stdout output — nothing else, so the
    # captured stdout is exactly the submission, byte for byte.
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
