"""Kitchen Candle: an original inspired-by Mahogany Teakwood recipe.

Writes one recipe card (<=1000 characters) to /output/entry.txt.
Built only from the public notes: rich mahogany, black teakwood,
dark oak and frosted lavender. Not the proprietary formula.
"""
import hashlib
import os

EXPECTED_BYTES = 967
EXPECTED_SHA256 = "29287852e028f751629d91a9a2394b74afd56366fdbcdb4da8d3c13717280f75"

RECIPE = """Mahogany Teakwood inspired-by kitchen candle (my own blend, public notes only)
One 200 ml jar, about 176 g poured.
Weigh: 160 g soy container wax; fragrance 16 g (10% load): rich mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g - woods lead, lavender just cools the top. Wick: one CD-12 cotton wick glue-dotted dead centre, held straight with a clothespin.
1. Melt wax in a jug in a pan of simmering water (never direct heat) to 82 C; off the heat.
2. Stir in all 16 g fragrance slowly for 2 full minutes so it binds, not sweats out later.
3. At 57 C pour slowly down the wick to dodge bubbles, keeping a spoonful back. Set undisturbed 4 hours; if a sinkhole opens by the wick, poke it and top up with the melted spare.
4. Trim wick to 5 mm. Cure lidded 10-14 days; soy lit early smells thin. First burn 2 hours, pool to the glass, or it tunnels.
Safety: heatproof surface, never unattended, never over 4 hours, stop for good at 1 cm of wax left."""


def main() -> None:
    text = RECIPE + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    raw = text.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, len(raw)
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
