#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (1-140 chars) to /output/entry.txt.
Deterministic: the same line every run, no randomness, no I/O
outside the output file.
"""
import os

ADVICE = "Your first day: answer the question they asked, not the one you wish they'd asked \u2014 then say what you'd check next."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)

if __name__ == "__main__":
    main()
