"""Miso-Caramel Pecan Doughnuts entry writer."""
import os
from pathlib import Path

RECIPE = """Miso-Caramel Pecan Doughnuts (makes 8)

Dough: 250g plain flour, 35g caster sugar, 4g instant yeast (1 tsp), 3g fine salt, 1 egg (50g), 90ml whole milk warmed to 38C, 40g unsalted butter, softened.
Topping: 80g caster sugar, 60ml double cream warmed, 15g white miso, 20g unsalted butter, 40g pecans toasted and roughly chopped, flaky salt.

1. Mix flour, sugar, yeast and salt. Add egg and warm milk; knead 5 min until smooth and stretchy (a small piece stretches thin without tearing).
2. Knead in the butter, 2 min, until elastic and glossy. Cover; rise 60 min at room temperature until doubled and a fingertip dent springs back halfway.
3. Roll on a lightly floured surface to 1cm thick. Cut 8 rings (8cm cutter, 3cm hole), re-rolling scraps once only. Rest on floured baking paper 30 min until puffy; a ring should feel light and hold a gentle dent.
4. Heat 5cm neutral oil in a heavy pan to 175C (a scrap of dough sizzles and floats within 5 seconds). Fry 3-4 at a time, 60-75 sec per side, until deep golden; let the oil return to 175C between batches. Drain on paper 2 min.
5. Melt the topping sugar in a dry pan over medium heat without stirring, swirling occasionally, 4-5 min until deep amber. Off the heat, whisk in warm cream slowly (it will bubble), then miso and butter until smooth; cool 3 min until it coats a spoon.
6. Dip the tops in warm caramel, scatter pecans and a pinch of flaky salt, set 10 min. Best within 4 hours; refresh 5 min in a 160C oven.
"""


def output_path():
    """Resolve the entry file location, honouring OUTPUT_DIR."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    return output_dir / "entry.txt"


def write_entry(target, text):
    """Write the recipe text deterministically as UTF-8."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return len(text)


def check_recipe(text):
    """Sanity-check the fixed recipe before writing it out."""
    lines = [line for line in text.splitlines() if line.strip()]
    assert lines[0].startswith("Miso-Caramel Pecan Doughnuts")
    assert sum(1 for line in lines if line[:2] in {"1.", "2.", "3.", "4.", "5.", "6."}) == 6
    return len(lines)


def main():
    line_count = check_recipe(RECIPE)
    target = output_path()
    size = write_entry(target, RECIPE)
    print(f"Wrote {target} ({size} chars, {line_count} non-empty lines)")


if __name__ == "__main__":
    main()
