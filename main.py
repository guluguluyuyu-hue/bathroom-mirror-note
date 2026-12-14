#!/usr/bin/env python3
"""Write the bathroom-mirror note entry to /output/entry.txt.

Competition: "The Funniest One-Line Note You'd Stick on a Bathroom Mirror"
on make.fun ($2 across 5 places). The gate requires UTF-8 text of
1-140 characters, not only white space; the judge weighs wit, warmth
and a real voice.
"""

import os

ENTRY = (
    "Morning. I took the cold shower so you don't have to "
    "— true love, now with goosebumps."
)


def validate(entry: str) -> None:
    """Check the note reads well at a glance in a bathroom mirror.

    A mirror note should speak to the person reading it, so it must
    address the reader directly ("you"), and it should be short
    enough to take in while brushing teeth: at most 20 words.
    """
    words = entry.replace("—", " ").split()
    assert "you" in [w.strip(".,!?;:").lower() for w in words], (
        "note should address the reader directly ('you')"
    )
    assert len(words) <= 20, f"note is {len(words)} words; keep it glance-readable (<= 20)"


def main() -> None:
    # Self-checks against the competition gate before writing.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    ENTRY.encode("utf-8")  # must be valid UTF-8 text
    validate(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
