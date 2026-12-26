import os

RECIPE = """Black Opium-inspired coffee-vanilla, 30 g (15% fragrance)
Weigh, 0.01 g scale (g): black coffee CO2 extract 1.50; vanilla absolute 1.20; jasmine absolute 0.36; orange blossom absolute 0.24; pear accord 0.36; pink pepper oil 0.12; patchouli oil 0.24; cedarwood oil 0.48; perfumer's alcohol 25.50.
Coffee leads vanilla: dark, bitter, deep gourmand, not cafe sweetness or dessert. Florals/pear just lift; patchouli/cedar ground it dryly, not swamping.
Method: in a glass beaker stir coffee, vanilla, patchouli and cedar with a splash of alcohol (warm bath if stiff). Stir in jasmine, orange blossom and pear, then pink pepper. Add rest of alcohol, mix, funnel into dark spray bottle.
Macerate cool and dark 4 weeks, shake briefly every few days. Chill 24 h, coffee-filter if cloudy, then cure 1 week more.
Patch test: one spray on inner elbow; wait 24-48 h; skip if itching/redness. Avoid eyes, broken skin and flames; follow suppliers' safe-use limits.
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(RECIPE)
    print(f"chars: {len(RECIPE)}")


if __name__ == "__main__":
    main()
