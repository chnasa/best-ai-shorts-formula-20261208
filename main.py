#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention (make.fun bounty).

Writes the winning formula (tournament champion) to /output/entry.txt.

Deterministic by design: the entry text is a fixed literal. No clock,
no randomness, no network, no secrets, no input files. Every run writes
the exact same bytes, whether /output is empty or already holds old files.
"""

import os

# Tournament champion (16 variants, 4-round Swiss, NIM Nemotron judge).
ENTRY_TEXT = "HOOK 0-2s:06:00 alarm+wallet $9.41\u2192$14.07;'I slept,my AI farmed\u2014did it win?' CAP word-by-word Montserrat64 bottom,$/times yellow=money. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'broke',25-30 balance+tomorrow?. TOOLS CapCut+ElevenLabs 1.0x. NEXT same 06:00 alarm."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {len(ENTRY_TEXT)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
