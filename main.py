import os

ENTRY = """Golden Hour — J'adore-inspired kitchen perfume (one 10 ml bottle)

You need fragrance oils, a 10 ml spray bottle, a small glass, and 8 g perfumer's alcohol (or high-proof vodka).

Base: musk 4 drops, vanilla 3, cedar 2, blackberry 1.
Heart: jasmine 6 drops, lily-of-the-valley 4, tuberose 3, freesia 2, rose 2, orchid 1, plum 1, violet 1.
Top: pear 3 drops, magnolia 3, melon 2, peach 2, mandarin 2, bergamot 2.

Stir the base into the alcohol first, so warm musk and vanilla anchor the blend. Add the heart florals next, swirling gently, then finish with the bright top notes and pour into the bottle. Shake, label, and macerate in a cool dark cupboard for 2 weeks, shaking every few days.

Patch-test one spray on your inner wrist; wait 24 hours before wearing, and stop if it itches. Sunny pear-citrus over lush jasmine, settling into soft vanilla musk."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
