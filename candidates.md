# Candidates — One Perfect Dish: The Indonesian Recipe Bounty

Judge criteria: one concrete dish; amounts + steps; authentically Indonesian
ingredients/aromatics/technique for the dish/region with no shortcut that
changes it; cookable without guessing (amounts, timings, heat, doneness
cues); desirable; every ingredient/step earns its place; 1–1000 characters
hard cap, length itself not scored.

## Option A — Ayam Woku Belanga (Manado, North Sulawesi) ✅ CHOSEN

- Pros: unmistakably regional signature aromatics in one pan — lemongrass,
  kaffir lime leaf, turmeric leaf, pandan, kemangi — plus a pounded
  shallot/chili/ginger/fresh-turmeric/candlenut paste. Real technique to
  show in few words: lime-salt marinade, fry paste until oil pools
  (pecah minyak cue), short covered simmer to a thick clinging sauce
  (belanga style, not soupy), basil folded in off the heat. Fiery, herbal,
  glossy — reads hungry. Every ingredient is load-bearing.
- Cons: turmeric leaf/pandan/kemangi are specialty items (mitigated: kemangi
  gets a lemon/Thai basil substitute; the leaves are the dish's identity, so
  no substitute is offered for them). Ingredient list is long.
- Char budget: ~950–990. Tight but fits because the method is only 4 steps
  and amounts compress well (g/tbsp/tsp/cm).

## Option B — Ayam Suwir Sambal Matah (Bali)

- Pros: very distinctive raw shallot/lemongrass/chili sambal bloomed with hot
  coconut oil and toasted terasi; short method, easily fits ~800 chars with
  room for sensory detail; bright and crunchy.
- Cons: risks reading as a condiment over plain poached chicken rather than
  one cooked dish; kecombrang (torch ginger) is hard to source and dropping
  it weakens authenticity; less sauce/gravy appeal over rice than woku.
- Char budget: ~780–850. Comfortable, but comfort is not scored.

## Option C — Nasi Goreng Kampung

- Pros: universally desirable, smoky wok technique, terasi + pounded chili
  paste is authentic; fits easily.
- Cons: the most predictable entry in the field; authenticity arguments
  (kecap manis or not, ikan bilis, kangkung) eat characters; needs day-old
  rice quantity and wok-heat cues, leaving less room for regional signature.
- Char budget: ~850–950.

Decision: Option A. It spends the full character budget on regional
authenticity and doneness cues, which is exactly what the judge weighs.

## Draft recipe (959 characters, verified by running main.py)

```text
Ayam Woku Belanga (Manado)
Serves 4.

800g bone-in chicken thighs/drumsticks
1 tbsp lime juice; 1 tsp salt
3 tbsp oil
Paste: 8 shallots, 5 garlic, 8 bird's-eye chilies, 3 red chilies, 3cm ginger, 3cm turmeric, 4 candlenuts
2 bruised lemongrass stalks; 4 torn kaffir lime leaves; 1 knotted turmeric leaf; 1 knotted pandan leaf
2 tomatoes, wedged; 1 tsp salt; 1/2 tsp sugar; 200ml water
60g kemangi (lemon/Thai basil) leaves; 2 sliced scallions

1. Rub chicken with lime/salt; rest 15 min, rinse, pat dry.
2. Pound/blend paste coarse. Fry in oil on medium with lemongrass/leaves 5-6 min, stirring, till deep orange, fragrant, oil pooling at edges.
3. Add chicken; toss 3 min. Add tomatoes, salt, sugar, water; cover, simmer low 25 min, turning once, till tender, juices clear, sauce thick and clinging. Uncover last 5 min if wet.
4. Off heat fold in kemangi/scallions; rest 2 min till just wilted, fiery, herbal and aromatic. Serve over rice with all the sauce.
```

Draft critique: "5 garlic" could be misread as heads; "turmeric" could be
powder instead of fresh rhizome; candlenuts are unavailable to many readers
with no fallback given. All three are guessing points — fix within budget.

## Final recipe (988 characters, verified; no trailing newline)

```text
Ayam Woku Belanga (Manado)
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
4. Off heat fold in kemangi/scallions; rest 2 min till just wilted, fiery, herbal and aromatic. Serve over rice with all the sauce.
```

Character count is the exact length of the string written to
`/output/entry.txt` (ASCII, so 988 chars = 988 bytes), confirmed after the
revision edit by re-running `python3 main.py` and measuring the file.
