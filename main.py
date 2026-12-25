"""One-line excuse for being late to work.

The joke is built like a tiny stand-up bit: a specific, believable workplace
detail (the office fridge, labelled lunches) collides with an absurdly
escalating cause, and the last clause lands the twist -- the excuse itself
becomes evidence of diligence. Kept well under the 140-character gate so it
reads in one breath at a desk.
"""

import os

# Tightened after a read-aloud pass: "yoghurt" is funnier and more specific
# than "labelled-lunch", and the treaty line lands faster.
EXCUSE = (
    "Sorry I'm late: someone's yoghurt declared independence in the office "
    "fridge, and I had to negotiate the treaty before it annexed my lunch."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
