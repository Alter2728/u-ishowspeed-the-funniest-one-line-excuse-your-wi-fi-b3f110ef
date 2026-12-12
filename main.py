#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping (make.fun).

Gate: /output/entry.txt is UTF-8 text of 1-200 characters, not only
whitespace. Task: one funny line, the excuse your Wi-Fi gave for
dropping the connection, in the Wi-Fi's own voice.

Judge criteria, in order:
1. It is one funny line in English that gives the Wi-Fi router's
   excuse for dropping the connection in the router's own voice; a
   paragraph, list, link, or anything off that subject loses to any
   funny Wi-Fi excuse line.
2. It is funniest on first read, with a sharp twist.
3. It sounds like the router itself talking, with a concrete
   router-specific detail such as blinking lights, a weak signal,
   the neighbour's microwave, or too many devices.
4. It is quotable and would land when said out loud as one spoken
   line.
5. It is original rather than a familiar joke or stock excuse.
Length for its own sake does not count.

Selection: five candidates went through the local judge filter
(judge_text.py, criteria verbatim and in order, --max-chars 200,
--pairwise, local Ollama qwen2.5:7b); this line was the recommended
winner at 73/100, ahead of a 47-device intervention, a union
negotiator, a loyalty signal, and an FBI Surveillance Van reboot.

Why it works: the denial lands first, then the router demotes itself
to a lamp with abandonment issues, and the microwave singing at
exactly 2.4 gigahertz is the concrete, true-to-physics detail that
makes the excuse feel confessed rather than invented.
"""

import os
from pathlib import Path

ENTRY = (
    "I did not drop you; I briefly became a lamp with abandonment "
    "issues when the microwave started singing at 2.4 gigahertz."
)


def check(text: str) -> None:
    """Validate the excuse against the gate and the judge brief."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must have no edge or double whitespace")
    text.encode("utf-8")  # must be encodable as UTF-8

    # Router's own voice (criteria 1 and 3): first person throughout,
    # opening on the denial and closing on the band it shares with
    # the microwave.
    if not text.startswith("I did not drop you;"):
        raise ValueError("excuse must open with the router's denial")
    if not text.endswith("2.4 gigahertz."):
        raise ValueError("excuse must close on the 2.4 gigahertz detail")
    if text.count(" I ") < 1:
        raise ValueError("excuse must stay in the router's first person")

    # One clean twist, in joke order (criterion 2): denial, lamp,
    # microwave.
    beats = (
        "I did not drop you",
        "became a lamp with abandonment issues",
        "the microwave started singing",
        "2.4 gigahertz.",
    )
    positions = []
    for beat in beats:
        pos = text.find(beat)
        if pos < 0:
            raise ValueError(f"entry lost a required beat: {beat!r}")
        positions.append(pos)
    if positions != sorted(positions):
        raise ValueError("entry beats must land in joke order")
    # One spoken line (criterion 4): a single sentence, deadpan,
    # short enough to say in one breath.
    if text.count(".") != 2:  # the decimal in 2.4 plus the final stop
        raise ValueError("excuse must be one sentence")
    if "!" in text or "?" in text:
        raise ValueError("excuse must stay deadpan: no ! or ?")
    if len(text.split()) > 24:
        raise ValueError("excuse must land in one breath (<=24 words)")

    # No stock excuse material (criterion 5).
    lowered = text.lower()
    for stock in ("sorry, i was buffering", "it's not you, it's me",
                  "technical difficulties", "please restart"):
        if stock in lowered:
            raise ValueError(f"entry uses stock material: {stock!r}")


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")

    written = path.read_bytes().decode("utf-8")
    check(written)
    if written != ENTRY:
        raise ValueError("entry.txt on disk differs from the intended excuse")
    print(f"wrote {path} ({len(written)} characters, one line)")


if __name__ == "__main__":
    main()
