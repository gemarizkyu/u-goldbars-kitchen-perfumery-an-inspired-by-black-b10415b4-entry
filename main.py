"""Kitchen perfumery: an inspired-by Black Opium recipe.

Writes one short recipe (at most 1000 characters) to
/output/entry.txt. A 30 g batch at about 18% aroma materials in
perfumer's alcohol: black coffee sits just above vanilla so the
blend stays dark and bitter, jasmine and orange blossom lift it,
pear and pink pepper sparkle briefly, and patchouli with cedar
grounds the dry-down. No sugar or caramel note is added, so the
vanilla rounds the coffee instead of turning it into dessert.
"""

import os

LINES = [
    "Midnight Roast (inspired-by, 30.00 g, ~18% in alcohol)",
    "Weigh (cosmetic-grade): perfumer's alcohol 24.45 g; black coffee absolute/CO2 1.60 g; vanilla oleoresin/absolute 1.40 g; jasmine absolute 0.55 g; patchouli oil 0.55 g; orange blossom absolute 0.45 g; cedarwood oil 0.40 g; pear accord 0.35 g; pink pepper oil 0.25 g.",
    "Coffee outweighs vanilla and nothing sugary is added, so it opens bitter and dark, not cafe-sweet; vanilla only rounds the edges.",
    "Method: patchouli, cedar, vanilla and coffee into a clean amber bottle, add half the alcohol, swirl to dissolve. Add jasmine, orange blossom, pear, then pink pepper last; top up, cap.",
    "Macerate 14 days dark, shaking gently daily week one, then cure 7 more days. Chill 48 h, paper-filter only if sediment forms; label with date/ingredients.",
    "Safety: obey any stricter supplier IFRA/skin limit. Patch-test one drop, inner elbow, 24-48 h; stop if it itches/reddens. Keep off broken skin, out of eyes, away from flame.",
]

ENTRY = "\n".join(LINES)


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
