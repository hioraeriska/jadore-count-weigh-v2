import os

LINES = [
    "Count It or Weigh It: The Golden Necklace — one 10.00 g bottle, 10% diluted oils, 84 drops = 2.52 g.",
    "Base 18 drops/0.54 g: musk 8, vanilla 5, cedar 3, blackberry 2.",
    "Heart 36 drops/1.08 g: jasmine 9, lily-of-the-valley 6, tuberose 6, freesia 4, rose 4, plum 3, orchid 2, violet 2.",
    "Top 30 drops/0.90 g: magnolia 7, pear 6, mandarin 5, bergamot 5, peach 4, melon 3.",
    "Perfumer's alcohol 7.48 g. Add base first, swirl 10 seconds; add heart, swirl again. Add top and alcohol, cap, shake 20 seconds.",
    "Macerate 14 days dark at 18-22C, shake days 1, 3, 7: pear-melon sparkle first, jasmine-tuberose bouquet by hour one, warm musk-vanilla-cedar last.",
    "Too heady? Swap 2 tuberose for 2 freesia. Faint fruit? +2 pear, -2 melon. Patch-test one spray inside the elbow, wait 24 hours, skip if skin itches or reddens.",
]


def validate_lines(lines):
    """Check the recipe stays complete and compact before writing it.

    Every section (base, heart, top) must be present, no line may be
    blank, and the whole entry must stay under a kilobyte so it reads
    as one short recipe card rather than a long essay.
    """
    if not lines or any(not line.strip() for line in lines):
        raise ValueError("recipe lines must all be non-empty")
    text = "\n".join(lines)
    for section in ("Base", "Heart", "Top"):
        if section not in text:
            raise ValueError(f"missing {section} section")
    if len(text.encode("utf-8")) >= 1024:
        raise ValueError("recipe text too long")
    return lines


def recipe_text():
    return "\n".join(validate_lines(LINES)) + "\n"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(recipe_text())


if __name__ == "__main__":
    main()
