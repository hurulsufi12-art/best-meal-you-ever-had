"""Best meal ever had — one sentence, at most 200 characters.

Writes the sentence to <output>/entry.txt (output dir from
MAKEFUN_OUTPUT_DIR, default /output). Gate (RULES.txt): the file must be
UTF-8 text of 1 to 200 characters, not only white space. The sentence is
validated against that gate BEFORE anything is written.

Stdlib only. Deterministic: a constant sentence, no randomness, no
network, no file reads.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "At a roadside warung outside Bukittinggi, the slow-cooked rendang "
    "fell apart on my spoon, coconut smoke hanging in the air, and my "
    "grandmother \u2014 who never praised food \u2014 asked for seconds."
)

MAX_CHARS = 200


def validate(text):
    """Check `text` against the entry gate; raise ValueError if it fails."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string, got %s" % type(text).__name__)
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the 200 limit"
                         % len(text))
    if not text.endswith("."):
        raise ValueError("entry must be one sentence ending with a period")
    if "!" in text or "?" in text:
        raise ValueError("entry must be one sentence, no ! or ?")
    if ". " in text:
        raise ValueError("entry must be one sentence, found '. ' inside")
    return text


def main():
    try:
        validate(SENTENCE)
    except ValueError as exc:
        print("gate check failed: %s" % exc, file=sys.stderr)
        return 2
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SENTENCE, encoding="utf-8")
    print("wrote %s (%d chars, %d bytes)"
          % (target, len(SENTENCE), len(SENTENCE.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
