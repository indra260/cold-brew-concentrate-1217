# Cold Brew Concentrate — 3 Active Minutes, Sift the Fines First

[![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![Rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/indra260/cold-brew-concentrate-1217/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![Reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/indra260/cold-brew-concentrate-1217/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entry for the make.fun bounty "The 3-Minute Barista Cold Brew
Concentrate Formula": one numbers-first recipe, written
deterministically to `/output/entry.txt` inside the 180-character
gate.

The formula spends its three active minutes in the right order.
Fines are sifted out of 100g of coarse coffee before any water
arrives, because that bitter dust is what over-extracts during a
long steep. Then a 30-second stir into 800g of cold filtered
water (1:8), lid on, and the fridge clock does the work for 16
hours. Paper-filter without squeezing — squeezing pushes the
bitter last drops through — and dilute 1:1 on ice.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program
checks its own output against the 1–180 character gate and for
every required recipe element before writing.
