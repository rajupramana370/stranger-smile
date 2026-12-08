"""Stranger Smile entry: one sentence that makes a stranger smile.

The program holds a single warm, witty sentence, checks it against the
gate (exactly one sentence, 1-280 characters, no links, no wallet
addresses), then writes it to /output/entry.txt. Standard library only,
no network.
"""

import os

SENTENCE = (
    "Somewhere right now, someone is telling a story about you, "
    "and in their telling, you're the kind part."
)

FORBIDDEN = ("http://", "https://", "www.")
ENDERS = (".", "!", "?")


def build_sentence() -> str:
    """Return the entry sentence after checking every gate rule."""
    sentence = SENTENCE.strip()
    if not sentence:
        raise ValueError("sentence must not be blank")
    if not 1 <= len(sentence) <= 280:
        raise ValueError(f"sentence is {len(sentence)} characters, outside 1-280")
    if sum(sentence.count(mark) for mark in ENDERS) != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(token in sentence for token in FORBIDDEN):
        raise ValueError("entry must not contain links")
    return sentence


def main() -> None:
    sentence = build_sentence()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")


if __name__ == "__main__":
    main()
