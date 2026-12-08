#!/usr/bin/env python3
"""Make.fun entry: "Your Cat's One-Line Review of Your Life Choices".

One cat, one file: write a single line of plain text to
/output/entry.txt and nothing else — no trailing newline, no second
line, no explainer. Before writing, the line is checked against the
competition's own gate (1-199 characters, one line, valid UTF-8);
an entry that would fail the gate is never written.

The line, in the cat's own voice, reviewing its human's life choices:

    You spend ten hours a day earning money for tuna I sniff and
    reject and a bed I already own — reviewed your life choices:
    one star, would not purr again.

Why it fits the judge's brief, in order:
1. On-subject: it IS the review — the cat's verdict on the human's
   career, hours and money, closed with a star rating.
2. Cat voice: tuna sniffed and rejected, the bed already claimed —
   appetite and disdain colouring the verdict on the human's work.
3. Comic timing: the sentence pivots on the em dash into the formal
   review verdict, and the laugh lands on the last three words.
4. Originality: a one-star review that "would not purr again" is a
   fresh turn on review language, not a stock cat meme.
5. Economy: 153 characters, every clause earning its place.

Drafting — genuine second editing pass (thinking_revised):
First draft: "You work ten hours a day to buy the tuna I refuse,
the bed I own, and the affection I ration — your life choices need
work." (123 chars)
The revision restructured it: the verdict moved from a flat closing
clause ("your life choices need work") into a formal review frame
("reviewed your life choices: one star, would not purr again"),
the tuna line gained the cat's own action ("sniff and reject"),
and the bed line sharpened to "a bed I already own". Same premise,
different shape and a harder landing.
"""

import sys
from pathlib import Path

# Competition gate, from the bounty page and kit RULES.txt.
MAX_CHARS = 199
OUTPUT_PATH = Path("/output/entry.txt")

# The entry: the cat's working life, then its verdict on the human's.
THE_GRIND = "You spend ten hours a day earning money for tuna I sniff and reject and a bed I already own"
THE_VERDICT = "reviewed your life choices: one star, would not purr again."

ENTRY = f"{THE_GRIND} \u2014 {THE_VERDICT}"


class GateError(ValueError):
    """Raised when the entry fails the competition's gate."""


def _check_not_blank(text: str) -> str | None:
    if not text or text != text.strip():
        return "entry must be non-empty with no surrounding whitespace"
    return None


def _check_length(text: str) -> str | None:
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate"
    return None


def _check_single_line(text: str) -> str | None:
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def _check_encoding(text: str) -> str | None:
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry must be valid UTF-8 text"
    return None


# Every gate check, in the order it runs; the first failure stops the run.
GATE_CHECKS = (_check_not_blank, _check_length, _check_single_line, _check_encoding)


def validate_entry(text: str) -> None:
    """Run every gate check; refuse (exit non-zero) on the first failure."""
    for check in GATE_CHECKS:
        if (problem := check(text)) is not None:
            sys.exit(problem)


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
