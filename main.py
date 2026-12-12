"""Funniest error message for real life: one sentence, one deadpan code."""

import os

MESSAGE = (
    "Error E_KEYS_NOT_FOUND: Every pocket searched twice; "
    "the keys were in the hand doing the searching all along."
)


def check_gate(text: str) -> None:
    # Gate: 1-180 UTF-8 chars, not only whitespace; brief: <=25 words.
    assert 1 <= len(text) <= 180, len(text)
    assert text.strip(), "entry must not be only whitespace"
    assert len(text.split()) <= 25, len(text.split())
    assert text.startswith("Error E_"), "needs a realistic error code"
    assert text.count(".") == 1 and text.endswith("."), "one sentence"


def main() -> None:
    check_gate(MESSAGE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)


if __name__ == "__main__":
    main()
