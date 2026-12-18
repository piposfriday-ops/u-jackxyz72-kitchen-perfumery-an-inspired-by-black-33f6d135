"""Beginner kitchen-perfumery recipe inspired by Black Opium's public notes."""

import os
from pathlib import Path

RECIPE = """Midnight Coffee-Vanilla (inspired-by, about 30 g at 20% strength)
Weigh on a 0.1 g scale: vanillin 1.5 g, coffee CO2 extract 0.9 g, jasmine absolute 0.8 g, orange blossom absolute 0.7 g, pear accord 0.6 g, patchouli oil 0.65 g, cedarwood oil 0.6 g, pink pepper oil 0.25 g, perfumer's alcohol (95% ethanol) 24 g.
1) Put alcohol in a clean amber bottle, add vanillin, cap, shake; stand in warm (not hot) water, away from flame, until dissolved.
2) Add patchouli, cedarwood, coffee, jasmine, orange blossom, pear, then pink pepper. Cap, shake 1 minute.
3) Macerate dark 14 days, shaking daily week one, then cure undisturbed 7 days; coffee-vanilla rounds out in week two. If cloudy, chill 2 hours, filter via coffee filter into a spray bottle.
Safety: flammable; keep from flame, eyes, broken skin. Patch-test one spray inside elbow, wait 24 h; stop if redness/itching. Too strong? Add 3 g alcohol, rest 3 days."""


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
