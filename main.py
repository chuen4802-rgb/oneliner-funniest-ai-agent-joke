#!/usr/bin/env python3
"""Funniest AI Agent Joke — one-liner entry.

Writes one original one-line joke about AI agents to /output/entry.txt.
Deterministic: every run writes the exact same bytes. Standard library only.
"""

import os

JOKE = (
    "I asked my AI agent for a simple summary; it apologized, "
    "invented three sources, and handed me a 40-page report titled "
    "'Why Your Question Was Actually Five Questions.'"
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The gate takes UTF-8 text of 1 to 280 characters, not only whitespace.
    assert 1 <= len(JOKE) <= 280, "joke must fit the 280-character gate"
    assert JOKE.strip(), "joke must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
