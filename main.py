#!/usr/bin/env python3
"""Write one concrete Indonesian recipe to /output/entry.txt."""

import os
from pathlib import Path

RECIPE = """Ayam Woku Belanga (Manado)
Serves 4.

800g bone-in chicken thighs/drumsticks
1 tbsp lime juice; 1 tsp salt
3 tbsp oil
Paste: 8 shallots, 5 garlic cloves, 8 bird's-eye chilies, 3 red chilies, 3cm ginger, 3cm fresh turmeric, 4 candlenuts (or macadamias)
2 bruised lemongrass stalks; 4 torn kaffir lime leaves; 1 knotted turmeric leaf; 1 knotted pandan leaf
2 tomatoes, wedged; 1 tsp salt; 1/2 tsp sugar; 200ml water
60g kemangi (lemon/Thai basil) leaves; 2 sliced scallions

1. Rub chicken with lime/salt; rest 15 min, rinse, pat dry.
2. Pound/blend paste coarse. Fry in oil on medium with lemongrass/leaves 5-6 min, stirring, till deep orange, fragrant, oil pooling at edges.
3. Add chicken; toss 3 min. Add tomatoes, salt, sugar, water; cover, simmer low 25 min, turning once, till tender, juices clear, sauce thick and clinging. Uncover last 5 min if wet.
4. Off heat fold in kemangi/scallions; rest 2 min till just wilted, fiery, herbal and aromatic. Serve over rice with all the sauce."""


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(RECIPE, encoding="utf-8")
        os.chmod(output, 0o644)
    except OSError:
        output = Path("./entry.txt")
        output.write_text(RECIPE, encoding="utf-8")
        os.chmod(output, 0o644)
    print(RECIPE)


if __name__ == "__main__":
    main()
