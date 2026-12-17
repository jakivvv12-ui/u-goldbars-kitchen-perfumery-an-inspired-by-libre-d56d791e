import os

TEXT = """Libre-inspired perfume, 30 g batch (18% fragrance oils)
Top: lavender 1.4 g, mandarin 1.2 g, blackcurrant 0.6 g, petitgrain 0.4 g
Heart: lavender 0.7 g, orange blossom 0.6 g, jasmine 0.5 g
Base: musk 0.5 g, vanilla 0.5 g, cedar 0.3 g, ambergris accord 0.3 g
Oils total 6.0 g + perfumer's alcohol 24.0 g = 30.0 g.
Mix oils in a glass vial, add alcohol, shake 1 minute. Rest dark and cool 14 days, shake daily. Chill 2 hours, filter through coffee paper into a spray bottle. Patch-test on inner elbow for 24 hours before wearing.
Why it works: bright lavender-citrus opens, warm orange blossom holds the middle, and musk-vanilla keeps the dry-down smooth for hours.
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
