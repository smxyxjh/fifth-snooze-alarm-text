"""Fifth snooze entry.

Prints one alarm-clock roast. The line is built from checked
fragments so the question, the broken sunrise promise, and the
blanket punchline each stay intact and exactly worded.
"""

from __future__ import annotations

import sys

# Three beats carry the joke: disbelief at the snooze count, the
# solemn promise made last night, and the blanket custody fight.
QUESTION = "Fifth snooze?"
PROMISE = "Last night you swore we'd run at sunrise"
PUNCHLINE = "now you're in a custody battle with a blanket"

EXPECTED = (
    "Fifth snooze? Last night you swore we'd run at sunrise; "
    "now you're in a custody battle with a blanket."
)


def clean_fragment(fragment: str, name: str) -> str:
    """Return a fragment, rejecting empty, padded, or doubled spaces."""
    if not isinstance(fragment, str):
        raise TypeError(f"{name} must be a string")
    cleaned = fragment.strip()
    if not cleaned or cleaned != fragment or "  " in cleaned:
        raise ValueError(f"{name} must be non-empty, unpadded, single-spaced")
    return cleaned


def build_roast() -> str:
    """Assemble the roast with its question and semicolon intact."""
    question = clean_fragment(QUESTION, "question")
    promise = clean_fragment(PROMISE, "promise")
    punchline = clean_fragment(PUNCHLINE, "punchline")
    if not question.endswith("?"):
        raise ValueError("question must end with a question mark")
    for name, fragment in (("promise", promise), ("punchline", punchline)):
        if fragment.endswith((".", ";", ",")):
            raise ValueError(f"{name} must not carry trailing punctuation")
    # The semicolon contrasts last night's ambition with this surrender.
    return f"{question} {promise}; {punchline}."


def check_roast(text: str) -> str:
    """Verify wording, punctuation, and both joke beats before display."""
    if text != EXPECTED or text.count("?") != 1 or text.count(";") != 1:
        raise ValueError(f"unexpected roast text: {text!r}")
    if "run at sunrise" not in text or not text.endswith("with a blanket."):
        raise ValueError("roast must keep the sunrise promise and blanket ending")
    return text


def main() -> int:
    """Print the roast and report success to the caller."""
    try:
        roast = check_roast(build_roast())
    except (TypeError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(roast)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
