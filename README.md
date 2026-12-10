[![make.fun · u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/cendelobening/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/cendelobening/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

# Sauvage at Home: One DIY Recipe

A make.fun entry. `main.py` (pure Python standard library, no dependencies)
writes one short DIY recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`): an original inspired-by formula recreating the Dior
Sauvage scent at home from its public notes — Calabrian bergamot on top;
Sichuan pepper, lavender and star anise in the heart; ambroxan and vanilla
at the base — with measurable proportions in drops, the order of mixing, a
14-day maceration, dilution to a 20% eau de parfum, and the safety notes a
home blender needs (patch test, flammable alcohol, ventilation, storage).

## Run

```sh
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), mode 0644
```

The program self-checks the recipe before writing: 1–1000 characters,
UTF-8, and all required elements (notes, maceration, dilution, safety)
present.
