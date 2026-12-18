#!/usr/bin/env python3
"""
Deterministic generator for vanilla-coffee room scent recipe entry.
Writes entry.txt to MAKEFUN_OUTPUT_DIR or /output.
"""

import hashlib
import os

ENTRY = """Low-oven vanilla-coffee salt — room scent only, NOT FOR SKIN.

Combine 30 g coarse sea salt, 15 g dried used coffee grounds and 1.5 g vanilla bean paste. Only ordinary kitchen ingredients are used. Spread thinly on a parchment-lined tray; bake at 90 °C / 195 °F for 12 minutes, only until fragrant, not browned. Cool 5 minutes, then place in a shallow wide-mouth jar. Warmth releases coffee-first aroma with softened vanilla and one bright mineral accent.

The scent lasts 6–8 hours. Scale the salt:grounds:paste ratio 20:10:1 by weight for any batch size. After it fades, return the jar to the 90 °C oven for 2 minutes; coffee aroma rises sharply through the room again and restores the vanilla-softened scent for another 6–8 hours, so one jar replaces a $45 luxury coffee-vanilla candle."""

def main():
    char_count = len(ENTRY)
    word_count = len(ENTRY.split())
    assert 730 <= char_count <= 795, f"Length {char_count} not in 730-795 band"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY)

    sha256 = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print(f"Characters: {char_count}")
    print(f"Words: {word_count}")
    print(f"SHA256: {sha256}")
    print("Length assertion passed.")


if __name__ == "__main__":
    main()