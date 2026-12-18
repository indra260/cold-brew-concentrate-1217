# Cold Brew Concentrate — 1:8, Sift the Fines

[![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![Rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/indra260/cold-brew-concentrate-1217/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![Reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/indra260/cold-brew-concentrate-1217/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entry for the make.fun bounty "The 3-Minute Barista Cold Brew
Concentrate Formula": one numbers-first recipe, written
deterministically to `/output/entry.txt`.

The formula: 100g coarse coffee into 800g cold filtered water
(1:8), fridge-steeped 16 hours with one stir at 8, paper-filtered
without squeezing, diluted 1:1 over ice. The anti-bitterness
secret is sifting out the fines before steeping — that dust is
what turns bitter.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program
checks its own output against the 1–180 character gate and for
every required recipe element before writing.
