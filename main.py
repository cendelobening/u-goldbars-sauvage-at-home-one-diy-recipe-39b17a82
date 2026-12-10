# SPDX-License-Identifier: MIT
"""Sauvage at Home: one DIY inspired-by eau de parfum recipe.

Writes a single short recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Pure Python standard library only.
"""

import os

# (ingredient, drops, note family, role in the scent)
NOTES = [
    ("Bergamot essential oil", 12, "citrus opening", "TOP"),
    ("Lavender essential oil", 8, "floral", "HEART"),
    ("Sichuan pepper essential oil", 3, "tingling spice", "HEART"),
    ("Star anise essential oil", 2, "sweet warmth", "HEART"),
    ("Ambroxan 10% solution", 6, "mineral amber", "BASE"),
    ("Vanilla absolute 10%", 4, "sweet", "BASE"),
]

CONCENTRATE_ML = 2
ALCOHOL_ML = 8
MACERATION_DAYS = 14
REST_HOURS = 48


def build_recipe() -> str:
    lines = [
        "SAUVAGE AT HOME — DIY eau de parfum, 10 ml at 20%",
        "",
        "CONCENTRATE — add in this order, swirling after each:",
    ]
    for i, (name, drops, note, role) in enumerate(NOTES, start=1):
        lines.append(f"{i}. {name} — {drops} drops ({role}: {note})")
    lines += [
        "",
        f"MACERATE: cap and rest {MACERATION_DAYS} days in a cool, dark place; shake once a day.",
        f"DILUTE: add {ALCOHOL_ML} ml perfumer's alcohol (190-proof ethanol) to the {CONCENTRATE_ML} ml concentrate — 10 ml at 20% (eau de parfum). Rest {REST_HOURS} hours; filter if cloudy.",
        "",
        "SAFETY: patch-test 1 drop on your inner arm; wait 24 hours before wearing. Alcohol is flammable — no flame or sparks; mix in a ventilated room. Store in dark glass, cool, away from heat and sun; keep from children. Stop use if skin reddens.",
        "",
    ]
    return "\n".join(lines)


REQUIRED_WORDS = (
    "Bergamot", "Lavender", "Sichuan pepper", "Star anise",
    "Ambroxan", "Vanilla", "MACERATE", "DILUTE", "SAFETY",
    "patch-test", "flammable", "ventilated",
)


def check_recipe(recipe: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not 1 <= len(recipe) <= 1000:
        raise SystemExit(f"recipe is {len(recipe)} chars, must be 1-1000")
    if not recipe.strip():
        raise SystemExit("recipe is only whitespace")
    recipe.encode("utf-8")  # raises if not encodable
    missing = [w for w in REQUIRED_WORDS if w not in recipe]
    if missing:
        raise SystemExit(f"recipe missing required elements: {missing}")


def main() -> None:
    recipe = build_recipe()
    check_recipe(recipe)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(recipe)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
