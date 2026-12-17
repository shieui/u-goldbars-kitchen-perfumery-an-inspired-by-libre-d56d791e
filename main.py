"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes the short DIY perfume recipe to /output/entry.txt in the
grader, falling back to ./output/entry.txt for a local run.
"""

import os

MAX_CHARS = 800

# Revised under the 800 cap, with the musk base note restored and
# the gram weights still summing to one 30g bottle.
RECIPE = """LAVENDER FREEDOM — inspired-by Libre, one 30g bottle
Original interpretation, not the proprietary formula.

WEIGH IN GRAMS
23.7g perfumer's alcohol (or 190-proof vodka)
Top: 1.8g lavender oil, 0.9g mandarin oil,
0.6g blackcurrant bud (10% dilution), 0.5g petitgrain oil
Heart: 0.8g orange blossom (10%), 0.6g jasmine (10%)
Base: 0.4g cedarwood oil, 0.3g vanilla (10%),
0.3g white musk accord (10%), 0.1g ambergris-style accord

METHOD
1. Add oils to a clean glass bottle, then the alcohol.
2. Cap, shake 30 seconds, label with the date.
3. Macerate dark and cool 2-4 weeks; shake every few days.
4. Rest 48 hours, decant into a spray bottle.

Tip: too sharp? Add 0.2g vanilla, rest 1 week.

SAFETY: Patch-test inner elbow, wait 24h; stop if irritated.
Keep from flames/eyes; never ingest."""


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def check(recipe):
    """Guard the gate: at most 800 chars, grams and safety present."""
    if len(recipe) > MAX_CHARS:
        raise ValueError(f"recipe is {len(recipe)} chars, cap is 800")
    for needed in ("GRAMS", "Macerate", "Patch-test"):
        if needed not in recipe:
            raise ValueError(f"recipe is missing: {needed}")
    return recipe


def main():
    check(RECIPE)
    path = output_path()
    # Byte-exact UTF-8; only our file is chmodded, never /output.
    payload = (check(RECIPE) + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    main()
