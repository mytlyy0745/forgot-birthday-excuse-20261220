#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday."""
import os

ENTRY_TEXT = "I bought your cake a month early, ate the whole thing checking for poison, survived, and the bakery now calls me 'the poison guy,' so I've been too ashamed to go back.\n"

assert 1 <= len(ENTRY_TEXT) <= 200, len(ENTRY_TEXT)
assert ENTRY_TEXT.count("\n") == 1 and ENTRY_TEXT.endswith("\n")

def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    print(ENTRY_TEXT, end="")
    print(f"[{len(ENTRY_TEXT)} chars incl newline]")

if __name__ == "__main__":
    main()
