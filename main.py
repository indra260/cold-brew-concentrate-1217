"""Cold brew concentrate formula, three active minutes.

Writes one short recipe to /output/entry.txt. The upgrade over a
plain ratio card is sequencing: fines are sifted out before any
water touches the coffee, so the bitter dust never extracts, and
the whole job is framed by the brief's three active minutes while
the fridge clock does the steeping. Deterministic, standard
library only, no network.
"""
import os

LINE = (
    "3 active minutes: sift fines from 100g coarse coffee, stir "
    "30s into 800g cold filtered water (1:8), lid; fridge 16h; "
    "paper-filter, no squeeze; dilute 1:1 on ice. "
    "The clock works."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 180, len(text)
    assert "\n" not in LINE
    for token in ("3 active minutes", "sift fines", "100g", "800g",
                  "1:8", "coarse", "30s", "lid", "16h",
                  "paper-filter", "no squeeze", "1:1"):
        assert token in LINE, token
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
