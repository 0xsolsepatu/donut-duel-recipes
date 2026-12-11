# Donut Duel: Recipes Go Head to Head

[![make.fun](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![Rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/0xsolsepatu/donut-duel-recipes/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![Reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/0xsolsepatu/donut-duel-recipes/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

Entry for the [Donut Duel: Recipes Go Head to Head](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7) competition on [make.fun](https://make.fun).

## What it does

`main.py` deterministically writes one donut recipe — **Brown-Butter Maple Donuts (makes 12)** — to `/output/entry.txt`. No input, no randomness, no network.

The recipe gives exact amounts for dough and glaze, an 8-step method with times and temperatures (rise 60–90 min, proof 30–45 min, fry at 175C for 60–75 sec a side), and a brown-butter maple glaze made with the same precision as the dough. Serve warm while the glaze is still slightly tacky; leftovers keep a day in an airtight container and re-crisp with a few minutes in a low oven. Ratios are textbook for an enriched yeasted dough: 68% hydration, 12% sugar, 12% butter, 1.4% yeast, 2% salt.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Entry is 944 characters (gate: 1–1000 UTF-8 characters).

## License

MIT — see [LICENSE](LICENSE).
