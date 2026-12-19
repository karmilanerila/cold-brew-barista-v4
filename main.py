"""Write the cold brew concentrate recipe entry.

Deterministic pure-stdlib program: every run writes the same recipe
text to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).

The recipe layers three anti-bitterness moves a home brewer can repeat
with a scale and a jar: beans rested 7-14 days after a medium roast so
no harsh gas or burnt edge enters the steep, fines sifted out of the
coarse grind so no bitter dust over-extracts, and 0.5g of salt in a
1:5 steep to suppress bitter taste, finished with a paper filter that
is never squeezed.
"""

import os

RECIPE = (
    "100g medium coffee, 7-14d post-roast, coarse (breadcrumbs), "
    "sift fines; jar+500g 20C water (1:5)+0.5g salt, stir 10s, "
    "lid 16h. Paper-filter, never squeeze. Mix 100g+200g (1:2)."
)


def output_path():
    """Return where entry.txt belongs for this run."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def checked_recipe():
    """Return the recipe, refusing anything outside the 1-180 gate.

    The gate is checked in both characters and UTF-8 bytes, and the
    two ratios the recipe promises (1:5 steep, 1:2 dilution) must be
    present verbatim, so an accidental edit cannot silently ship a
    recipe that no longer matches its own numbers.
    """
    text = RECIPE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError("recipe must be 1-180 characters")
    if len(text.encode("utf-8")) > 180:
        raise ValueError("recipe must be at most 180 bytes")
    for ratio in ("(1:5)", "(1:2)"):
        if ratio not in text:
            raise ValueError("recipe is missing ratio " + ratio)
    return text


def main():
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    data = checked_recipe().encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
