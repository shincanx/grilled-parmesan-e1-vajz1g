"""Parmesan Lace Crust — a one-line grilled cheese with a shattering edge.

The whole trick lives on the outside of the sandwich, not the middle.
Mayonnaise spread thin on thick white bread browns more evenly than
butter because its egg and oil emulsion clings to every crumb instead
of pooling in the pan, so the crust turns uniformly golden while the
interior stays soft enough to compress around the melting cheese.

Inside, American cheese supplies the reliable molten pull and the
salty, nostalgic backbone, while Monterey Jack adds a gentler dairy
sweetness and a stretch that does not break into greasy strings.
A restrained smear of Dijon cuts through that richness with mustard
heat and acidity, keeping two cheeses from tasting flat or heavy.

Cooking over medium-low heat for three minutes a side gives the
thick bread time to toast without scorching and lets the centre
reach a full melt before the exterior races ahead. The final move is
the namesake one: flipping the sandwich onto a scattering of grated
parmesan so the hard cheese fries directly against the hot bread,
fusing into a lacy, crisp, umami crust that crackles at the edges
and clings in delicate shards rather than sliding off in a sheet.

That contrast is the point — crisp parmesan lace outside, tender
mayo-toasted crumb beneath it, and a molten two-cheese centre with
just enough Dijon bite to make the next bite feel necessary. Rest
it for thirty seconds before cutting so the lace sets into shards
instead of tearing, and the cheese pull stays glossy, not runny.
"""

import os
from pathlib import Path

# The single recipe line, kept exactly as the entry requires: one
# sentence, no trailing commentary, ready for a judge to read cold.
ENTRY_TEXT = (
    "Spread mayo on thick white bread outsides, layer American and "
    "Monterey Jack with a smear of Dijon inside, medium-low 3min a "
    "side—flip onto grated parmesan for a lacy cheese crust."
)


def output_path() -> Path:
    """Resolve where entry.txt belongs in this run's environment.

    The grader advertises its output directory through the
    MAKEFUN_OUTPUT_DIR environment variable, so that location wins
    whenever it is set. When the variable is absent — a local smoke
    test, or a harness that mounts a fixed volume — the conventional
    fallback is /output/entry.txt, matching the platform default.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    """Write the one-line recipe to entry.txt, creating folders first."""
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(destination)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
