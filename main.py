"""A family scene for the 'Make the AI Judge Feel Proud' bounty.

The scene: Dad burns Sunday's pancakes, the youngest gives them a tiny
garden funeral complete with a toothpick cross, and Grandpa rescues the
morning by eating one anyway. It fits the judge's brief in priority
order: a real family fills the page in two sentences and the moment is
warm enough to make a judge smile; the affection is genuine, shown in
what the family does rather than sentiment pasted on afterwards; the
humour is light and recognisable, built on Grandpa's wry verdict and
the family's laughing surrender; no word is wasted; and the specific,
fresh details -- the toothpick cross and 'crispy' as a love language --
lift it above a greeting-card line.
"""

import os

TEXT = (
    "Dad burned Sunday's pancakes, so my little sister gave them a tiny "
    "funeral in the garden, toothpick cross and all. Grandpa ate one "
    "anyway \u2014 'Crispy is a love language' \u2014 and suddenly we were "
    "all eating them with him, laughing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
