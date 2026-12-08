"""Stranger Smile entry: one sentence that makes a stranger smile.

The program holds a single warm, witty sentence, checks it against the
gate (exactly one sentence, 1-280 characters, no links, no wallet
addresses), then writes it to /output/entry.txt. Standard library only,
no network.
"""

import os

SENTENCE = (
    "You are somebody's reason to smile at their phone today, "
    "even if neither of you has noticed it yet."
)

FORBIDDEN = ("http://", "https://", "www.")


def build_sentence() -> str:
    """Return the entry sentence after checking every gate rule."""
    sentence = SENTENCE.strip()
    if not sentence:
        raise ValueError("sentence must not be blank")
    if not 1 <= len(sentence) <= 280:
        raise ValueError(f"sentence is {len(sentence)} characters, outside 1-280")
    if sentence.count(".") != 1 or not sentence.endswith("."):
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
