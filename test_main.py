"""Gate and completeness checks for the Sun-Pearl recipe."""

import re

from main import ALCOHOL_GRAMS, BASE, HEART, TOP, build_recipe, total_grams

TEXT = build_recipe()
LOWER = TEXT.lower()

TOP_NOTES = ["pear", "melon", "magnolia", "peach", "mandarin", "bergamot"]
HEART_NOTES = [
    "jasmine", "lily-of-the-valley", "tuberose", "freesia",
    "rose", "orchid", "plum", "violet",
]
BASE_NOTES = ["musk", "vanilla", "cedar", "blackberry"]


def test_gate_length_and_content():
    assert 1 <= len(TEXT) <= 900
    assert TEXT.strip()
    TEXT.encode("utf-8")  # must be valid UTF-8 text


def test_all_named_notes_present_with_grams():
    for note in TOP_NOTES + HEART_NOTES + BASE_NOTES:
        assert re.search(rf"{re.escape(note)} \d+\.\d\d" + "g", LOWER), note
    assert f"perfumer's alcohol {ALCOHOL_GRAMS:.2f}g" in LOWER


def test_notes_sit_in_the_right_tiers():
    lines = {line.split(":")[0]: line.lower() for line in TEXT.splitlines()
             if ":" in line}
    for note in BASE_NOTES:
        assert note in lines["Base"], note
    for note in HEART_NOTES:
        assert note in lines["Heart"], note
    for note in TOP_NOTES:
        assert note in lines["Top"], note


def test_formula_totals_one_small_bottle():
    assert len(BASE) == 4 and len(HEART) == 8 and len(TOP) == 6
    fragrance = sum(g for _, g in BASE + HEART + TOP)
    assert round(fragrance, 2) == 1.70
    assert total_grams() == 8.50
    assert "10 ml" in TEXT
    # Heart-led balance: heart outweighs top and base.
    assert sum(g for _, g in HEART) > sum(g for _, g in TOP)
    assert sum(g for _, g in HEART) > sum(g for _, g in BASE)


def test_mixing_order_base_heart_top_in_three_sentences():
    mix = next(line for line in TEXT.splitlines() if line.startswith("Mix:"))
    assert mix.index("base") < mix.index("heart") < mix.index("top")
    sentences = [s for s in mix.split(".") if s.strip()]
    assert 2 <= len(sentences) <= 3


def test_maceration_and_patch_test():
    assert "macerate 14 days" in LOWER
    assert "patch test" in LOWER
    assert "24 hours" in LOWER


def test_inspired_by_not_proprietary():
    assert "inspired-by j'adore" in LOWER
    assert "original" in LOWER


if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn()
            print(f"ok {name}")
    print(f"all tests passed ({len(TEXT)} chars)")
