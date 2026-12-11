#!/usr/bin/env python3
"""Bergamot pepper, ambroxan base: deterministic entry program.

Standard library only, no network. Revised after gate check. Revised after gate check, proportions in ml. Writes the entry text to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = "Sauvage-inspired home blend (original, not the commercial formula), makes 30 ml at 15%.\nMaterials (ml, fragrance oils/isolates from a perfumery supplier): Calabrian bergamot 1.35, Sichuan pepper CO2 0.45, lavender 0.90, star anise 0.18, ambroxan (10% in DPG) 1.35, vanilla absolute (10%) 0.27; perfumer's alcohol to 30.00.\nOrder: dissolve ambroxan and vanilla in 10 ml alcohol, add lavender, anise and pepper, rest 10 minutes, add bergamot last, then top up with alcohol and shake gently.\nMacerate sealed in amber glass 14 days in the dark, shaking every second day; chill 24 h, filter through a coffee filter if cloudy.\nDilution: the 4.50 ml concentrate in 30 ml total is 15% eau de parfum strength; for 10%, use 3.00 ml concentrate.\nSafety: patch-test on the inner elbow for 24 h, keep off broken skin and away from eyes, do not ingest, keep away from flame, and stop if irritation appears; bergamot can photosensitise, so use bergaptene-free (FCF) oil."
MAX_CHARS = 0


def check_entry(text):
    """Gate checks for the sauvage recipe: trimmed, length cap, single line when capped tight."""
    if not text or text != text.strip():
        raise ValueError("entry must be trimmed")
    if MAX_CHARS and len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    if MAX_CHARS and MAX_CHARS <= 280 and "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    text = check_entry(ENTRY)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(f"entry saved to {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
