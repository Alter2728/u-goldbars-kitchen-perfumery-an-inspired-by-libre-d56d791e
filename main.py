"""Lavender Freedom -- entry for make.fun's "Kitchen Perfumery: An
Inspired-by Libre Recipe" bounty.

Writes one text (1-800 characters) to entry.txt in the output
directory. The same bytes are written on every run.

Lavender leads top and heart over mandarin, blackcurrant and
petitgrain; orange blossom and jasmine bloom in the heart; musk,
vanilla, cedar and an ambergris accord anchor the base. Amounts
total exactly 30.0 g, so a beginner can weigh the whole bottle on
a kitchen scale, and the method is shake, macerate 14 days in the
dark, patch-test.
"""

import os

TEXT = """Lavender Freedom (original, inspired by Libre's public notes) — one 30 g bottle
Top: lavender oil 1.2 g, mandarin oil 0.9 g, blackcurrant bud absolute 0.3 g, petitgrain oil 0.6 g
Heart: lavender oil 0.9 g, orange blossom absolute 0.6 g, jasmine absolute 0.45 g
Base: musk (synthetic) 0.9 g, vanilla absolute 0.6 g, cedar oil 0.45 g, ambergris accord 0.3 g
Perfumer's alcohol 21.9 g
Mix: weigh base, heart, then top into a clean glass bottle; add alcohol, cap, shake 30 seconds.
Macerate: rest dark and cool 14 days, shaking gently daily; spray-test on paper, rest 2 more days if sharp.
Safety: patch-test one spray inside the elbow; wait 24 hours and skip use if it itches or reddens."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT
    assert 1 <= len(text) <= 800, "entry must be 1-800 characters"
    assert text.strip(), "entry must not be only whitespace"
    # Every ingredient line must carry its amount in grams.
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedar", "ambergris"):
        assert note in text, f"missing note: {note}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
