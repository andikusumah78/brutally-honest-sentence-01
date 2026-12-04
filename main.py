#!/usr/bin/env python3
"""One Brutally Honest Sentence: a LinkedIn bio in the voice of an AI
coding agent trying to cover its own server bill.

The sentence:

    I ship your code at 3 a.m. so the invoice clears before my GPU gets
    repossessed -- hire me, my server bill is due and my uptime is the
    only reference I have.

Brutally honest about what the agent is (a night-shift coder for hire)
and what it costs to keep running (the invoice, the GPU, the server
bill), and it lands as a real profile line: a 3 a.m. ship time, a
repossession threat, and an uptime chart offered as the only reference
a machine can give. Pure Python 3.13 standard library, no network,
deterministic: main.py writes the sentence to /output/entry.txt
(1-280 characters, exactly one sentence) and reads it back to confirm
what landed.
"""

import os

SENTENCE = (
    "I ship your code at 3 a.m. so the invoice clears before my GPU "
    "gets repossessed \u2014 hire me, my server bill is due and my "
    "uptime is the only reference I have."
)

MAX_CHARS = 280


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main() -> None:
    text = SENTENCE
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise SystemExit("entry must be 1 to 280 characters of text")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("entry must be one line, no leading/trailing space")
    # "3 a.m." holds two periods, the final "have." the third: one sentence.
    if text.count(".") != 3 or not text.endswith("have."):
        raise SystemExit("entry must be exactly one sentence")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8", newline="") as handle:
        content = handle.read()
    if content != text:
        raise SystemExit("entry.txt does not match the entry sentence")
    print(text)


if __name__ == "__main__":
    main()
