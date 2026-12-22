"""Write a short inspired-by perfume recipe for the judge."""

import os

ENTRY = """J'adore-inspired kitchen perfume, 50g bottle (0.1g kitchen scale)
Safety: stay within each oil's supplier IFRA Cat 4 limit; patch-test a drop inside elbow, wash off at 30 min if it stings/reddens, wait 24h, stop if irritated.
Fragrance oils — Base: musk 1.0g, vanilla 0.5g, cedar 0.4g, blackberry 0.2g. Heart: jasmine 0.9g, lily-of-the-valley 0.6g, tuberose 0.5g, freesia 0.3g, rose 0.5g, orchid 0.3g, plum 0.2g, violet 0.2g. Top: pear 0.5g, melon 0.3g, magnolia 0.4g, peach 0.4g, mandarin 0.3g, bergamot 0.5g. Perfumer's alcohol 42.0g; fragrance 8.0g = 16% of 50.0g.
In clean glass mix base, stir in heart, then top. Add alcohol slowly, cap, shake 30 sec. Macerate dark/cool 21 days (shake daily week 1, then every 3 days), rest 7 more days, spray.
Jasmine leads, pear-bergamot sparkles, musk-vanilla anchors: fruit softens into white flowers, warm, wearable, not soapy."""


def main():
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            print(f"wrote {len(ENTRY)} chars to {target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
