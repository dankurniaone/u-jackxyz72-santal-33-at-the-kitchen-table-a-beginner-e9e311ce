"""Write the Santal 33 inspired beginner recipe to the judge output file."""

import os

RECIPE = """Kitchen-Table Santal, inspired by Santal 33 (not the original formula)
100 g batch, about 20% strength. Use a 0.1 g scale and a clean glass spray bottle.

7.0 g sandalwood oil or accord
3.0 g iris accord
2.5 g leather accord
2.5 g cedarwood oil
2.0 g ambroxan, 10% dilution
1.5 g papyrus accord
1.0 g violet accord, 10% dilution
0.5 g cardamom oil
80.0 g perfumer's alcohol
Total: 100.0 g. The sandalwood leads, iris powders it, leather and cedar dry it out.

1. Weigh the eight scent materials into the bottle, cap, shake 1 minute.
2. Add the alcohol, cap, shake 30 seconds. Label with the date.
3. Macerate 14 days in a dark cupboard, shaking daily for the first 7 days, then rest. Four weeks is better if you can wait.
4. Test on paper first: cardamom sparkles, iris and violet soften, sandalwood and leather last.

Patch test first: one small spray inside the elbow, wait 24 hours; skip it if skin turns red, itchy or sore. Keep away from eyes, broken skin, children and flame.
"""


def main() -> None:
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))

    written = 0
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(RECIPE)
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()
