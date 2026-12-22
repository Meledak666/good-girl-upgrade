"""After-Dark Stiletto: a kitchen perfumery homage in one text."""

RECIPE = (
    "After-Dark Stiletto - a kitchen homage, not the original. For 30 ml eau de parfum "
    "at 20%: dissolve 6.0 g fragrance oils in 24.0 g perfumer's alcohol. Top: 0.9 g "
    "bergamot, 0.6 g lemon, 0.5 g almond, 0.4 g coffee. Heart: 0.8 g jasmine sambac, "
    "0.7 g tuberose, 0.6 g orris butter, 0.4 g rose. Base: 0.5 g tonka, 0.3 g cacao, "
    "0.2 g sandalwood, 0.1 g vanilla. Weigh to 0.01 g, add the oils to the alcohol in "
    "a dark glass bottle, shake 2 minutes, macerate 14 days away from light shaking "
    "daily, rest 7 more days, chill 24 hours, then paper-filter into a 30 ml atomizer. "
    "Patch-test first, respect the IFRA limits of your oils, and label the bottle with "
    "date and batch. Wear one spray at 7 p.m.: coffee and almond open, white flowers "
    "take the evening, and tonka is still there after midnight."
)


def render_recipe():
    return RECIPE


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(render_recipe())
