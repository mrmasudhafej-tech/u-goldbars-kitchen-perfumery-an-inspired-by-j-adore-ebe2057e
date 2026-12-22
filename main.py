"""Sun-Pearl: an original kitchen perfume inspired by J'adore's public notes.

The blend is heart-led on purpose: a generous white-floral centre keeps
it recognisably in that family, the fruity top stays a sparkle instead
of syrup, and the musk-vanilla base gives a warm, wearable dry-down.
Amounts are grams for one 10 ml spray bottle (8.50 g total, of which
1.70 g -- 20% -- is fragrance oil). Rewritten entry; output unchanged.
"""

from pathlib import Path

# Display order is base/heart/top; mixing runs base -> heart -> top.
TIERS = [
    ("Base", [
        ("musk", 0.20),
        ("vanilla", 0.15),
        ("cedar", 0.10),
        ("blackberry", 0.05),
    ]),
    ("Heart", [
        ("jasmine", 0.20),
        ("lily-of-the-valley", 0.15),
        ("tuberose", 0.12),
        ("freesia", 0.10),
        ("rose", 0.10),
        ("orchid", 0.05),
        ("plum", 0.05),
        ("violet", 0.03),
    ]),
    ("Top", [
        ("pear", 0.10),
        ("melon", 0.07),
        ("magnolia", 0.07),
        ("peach", 0.06),
        ("mandarin", 0.05),
        ("bergamot", 0.05),
    ]),
]

ALCOHOL_GRAMS = 6.80


def tier_line(label, notes):
    """Render one tier as 'Label: name 0.00g, name 0.00g.'"""
    parts = ", ".join(f"{name} {grams:.2f}g" for name, grams in notes)
    return f"{label}: {parts}."


def fragrance_grams():
    return round(sum(g for _, notes in TIERS for _, g in notes), 2)


def total_grams():
    return round(fragrance_grams() + ALCOHOL_GRAMS, 2)


def build_recipe():
    """Assemble the entry text; it must stay within the 1-900 char gate."""
    assert fragrance_grams() == 1.70, fragrance_grams()
    assert total_grams() == 8.50, total_grams()
    lines = [
        "Sun-Pearl — original inspired-by J'adore, one 10 ml spray "
        "(8.50g, 20% fragrance)",
        "Use skin-safe fragrance oils; weigh on a 0.01g scale.",
    ]
    lines += [tier_line(label, notes) for label, notes in TIERS]
    lines += [
        f"Carrier: perfumer's alcohol {ALCOHOL_GRAMS:.2f}g.",
        "Mix: Stir base into alcohol in a clean bottle until clear. "
        "Swirl in heart for 20 seconds, then top, keeping pear-citrus "
        "bright. Cap, shake gently and label the date.",
        "Macerate 14 days cool and dark, shaking every 2 days; it settles "
        "from pear-citrus sparkle to creamy white flowers on warm musk.",
        "Patch test: dab inside elbow, wait 24 hours; skip if itching "
        "or redness appears.",
        "Two sprays are plenty; keep away from flame.",
    ]
    text = "\n".join(lines)
    assert 1 <= len(text) <= 900, len(text)
    assert text.strip()
    return text


def main():
    """Write the recipe to the grader path, echoing it for local runs."""
    text = build_recipe()
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        # Local run outside the grader sandbox: keep the same layout nearby.
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    print(text)
    print(f"\n[{len(text)} chars -> {out}]")


if __name__ == "__main__":
    main()
