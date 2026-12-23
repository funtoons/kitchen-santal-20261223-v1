import os

ENTRY = """Santal 33-inspired EDP - 10.00 g concentrate
TOP (0.80 g): cardamom oil 0.35 g; violet-leaf absolute 10% in DPG 0.45 g.
HEART (2.70 g): alpha-ionone 0.90 g; cypriol (papyrus) oil 0.40 g; Atlas cedarwood 1.40 g.
BASE (6.50 g): Sandalore 2.20 g; Javanol 0.60 g; amyris oil 1.20 g; Iso E Super 1.50 g; ambroxan 0.70 g; isobutyl quinoline 10% in DPG 0.30 g.
Balance: creamy sandalwood core, dry cedar/papyrus, green cardamom lift, trace leather.
Dilution: 1.80 g concentrate + 8.20 g perfumer's alcohol = 10.00 g at 18%.
Method: on a 0.01 g scale, weigh base, heart, then top into amber glass; swirl until the ambroxan dissolves. Rest concentrate 7 days dark, add alcohol, macerate 4 weeks cool/dark, shaking gently every few days; chill and paper-filter only if hazy, then bottle.
Safety: patch-test one spray inside the elbow; wait 24-48 hours and do not use if itching or redness appears. Avoid eyes and broken skin, keep from flame and children, and follow each supplier's SDS/IFRA limit.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
