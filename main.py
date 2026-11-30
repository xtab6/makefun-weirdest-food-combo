"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

The program writes a single line to ``/output/entry.txt``: a defense of a
weird food combination, judged pairwise by an AI food-writer judge on
weirdness defended, persuasion, wit, originality and craft.

The combo: hot Indomie noodles folded into cold vanilla ice cream.
Why it belongs together, in the judge's own order of criteria:

1. Weirdness defended, foods named: Indomie (salty, smoky instant
   noodles) against vanilla ice cream — a pairing most people would
   call a dare, not dinner.
2. Persuasion, concrete reason: temperature and texture do the work.
   The hot salty strands soften into silk in the cold cream, and the
   cream turns smoky-sweet from the noodle seasoning — salty against
   sweet, hot against cold, springy against smooth.
3. Wit: the midnight-snack framing — the thing you would mock at
   noon is the thing you crave at 2 a.m.
4. Originality: instant noodles in ice cream is not one of the
   field's usual suspects (no pickles in a milkshake, no soy sauce
   on ice cream here); the warung-at-midnight angle is its own.
5. Craft: one tight sentence, every word earning its place, well
   under the 200-character gate.

The program itself is deliberately boring: a fixed string, written
exactly, validated against the gate (1-199 characters, UTF-8, one
line, not only whitespace), so two runs are byte-identical.
"""

import os
import sys

# The entry. One sentence, no trailing newline in the file: the gate
# counts the file's characters, so what is written is exactly this.
ENTRY = (
    "Hot Indomie noodles folded into cold vanilla ice cream: the salty "
    "strands soften into silk, the cream turns smoky-sweet, and the "
    "midnight snack you'd mock becomes the one you crave at 2 a.m."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 199
# characters, not only white space. Fail loudly here rather than
# shipping an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    """Check the entry against the sealed scorer's gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return text


def main():
    line = validate(ENTRY)
    # The grader sets MAKEFUN_OUTPUT_DIR=/output; default to /output
    # so the same code runs unchanged in the sandbox and locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    # Write a fresh file, never remove the output directory itself:
    # the grader mounts it and removing it fails with EPERM.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
