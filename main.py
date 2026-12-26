"""Kitchen Perfumery: The Inspired-by Santal 33 Formula.

Writes a concise DIY fragrance formula (top/heart/base notes in grams,
dilution ratio, mixing + maceration steps, patch-test note) to
/output/entry.txt. Runs with the standard library only.
"""

import os

ENTRY = """SANTAL 33-INSPIRED EDP — 10 mL, 20% concentrate
CONCENTRATE (2.00 g total):
Top — cardamom CO2 0.10 g, violet leaf absolute 0.05 g.
Heart — iris butter (orris) 0.15 g, ambrette seed absolute 0.10 g.
Base — sandalwood oil 0.90 g, Virginia cedarwood 0.35 g, benzoin resinoid 0.16 g, Iso E Super 0.10 g, Ambroxan 0.08 g, isobutyl quinoline 0.01 g.
DILUTION: add 8.00 g perfumer's alcohol (190 proof) to the concentrate and swirl until clear. Final: 20% parfum, about 10 mL.
MIX: weigh base notes first into a 15 mL amber bottle, add heart then top, cap and shake 30 s.
MACERATE 4-6 weeks in a cool dark place; shake once a week. Chill 24 h, filter through a coffee filter, rest 48 h before wearing.
PATCH TEST: dab 1 drop on the inner forearm; wait 24 h (48 h if sensitive skin). Stop if redness or itching appears. Never apply the undiluted concentrate; keep isobutyl quinoline at this trace dose only. Store away from heat and sunlight."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
