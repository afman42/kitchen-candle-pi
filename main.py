"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe.

Writes a DIY scented candle recipe to /output/entry.txt (or MAKEFUN_OUTPUT_DIR).
Deterministic, standard library only.
"""

import os

ENTRY_TEXT = """Mahogany Teakwood, Inspired-By Kitchen Candle (original blend from public notes, not the proprietary formula)
Makes one 220 g candle in a heatproof 250 ml jar.
Need: 200 g soy-coconut wax; 20 g fragrance oil (10% load): 8 g rich mahogany, 6 g black teakwood, 4 g dark oak, 2 g frosted lavender; one 1 g cotton wick for a 75 mm jar (CD-14/ECO-14), sticker, thermometer, jug, scale.
1. Stick the wick dead-centre; hold it taut with a pencil across the rim.
2. Melt wax in a water bath to 75°C, never over direct heat; remove from heat.
3. At 65°C stir in all 20 g fragrance slowly for 2 minutes, scraping the jug, so cool lavender lifts the warm woods without drowning them.
4. Cool to 55°C, pour slowly down the side, tap out bubbles, top up any sinkhole after 20 minutes.
5. Cool undisturbed 24 hours, trim wick to 6 mm, cure 7 days before first burn for fuller throw.
Safety: burn on a heatproof surface away from drafts, never unattended, stop with 12 mm wax left."""


REQUIRED_PHRASES = (
    "mahogany",
    "black teakwood",
    "dark oak",
    "frosted lavender",
    "200 g",
    "20 g",
    "cure 7 days",
    "Safety:",
    "75",  # melt temperature
    "55",  # pour temperature
)


def validate(text):
    """Check length and required recipe phrases; raise ValueError otherwise."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry text must be 1..1000 characters, got {len(text)}")
    missing = [phrase for phrase in REQUIRED_PHRASES if phrase not in text]
    if missing:
        raise ValueError(f"entry text is missing required phrases: {missing}")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    validate(ENTRY_TEXT)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
