"""Madam Moiselle perfume recipe entry.

The grader runs this file (Python 3.13, standard library only, no
network) and expects one text at /output/entry.txt: UTF-8 text of
1 to 280 characters, not only white space.

The recipe is an original "inspired by" recreation of the Madam
Moiselle scent from its public notes: top orange, mandarin, bergamot
and orange blossom; heart Turkish rose, jasmine, ylang ylang and
mimosa; base patchouli, white musk, vanilla, vetiver, tonka and
opoponax. It gives drop proportions for a 30 ml bottle, a 14-day
maceration step and safety notes. The program writes the recipe
deterministically: the same run always produces the same file.
"""

import os
import sys

RECIPE = (
    "Madam Moiselle DIY 30ml: top: orange 4, mandarin 3, bergamot 3, "
    "orange blossom 2; heart: Turkish rose 4, jasmine 3, ylang ylang 2, "
    "mimosa 2; base: patchouli 2, white musk 2, vanilla 2, vetiver 1, "
    "tonka 1, opoponax 1 drops. Add alcohol to 30ml; rest 14d. "
    "Patch-test; flammable."
)

# Every public note of the Madam Moiselle scent profile, grouped
# the way the recipe lists them. The run refuses to write a recipe
# that drops one of them.
NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka",
    "opoponax",
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT = os.path.join(OUTPUT_DIR, "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 280


def check(text):
    """Check the recipe against the competition's gate."""
    if not text.strip():
        raise ValueError("recipe is empty or only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"recipe is {len(text)} characters, outside "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise ValueError("recipe is over 280 bytes as UTF-8")
    missing = [note for note in NOTES if note not in text]
    if missing:
        raise ValueError(f"recipe is missing notes: {', '.join(missing)}")


def main():
    check(RECIPE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    # Verify the file landed intact before reporting success.
    with open(OUTPUT, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != RECIPE:
        raise ValueError("written entry does not match the recipe")
    check(written)
    print(f"wrote {OUTPUT}: {len(written)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
