"""Christmas Day Bitcoin Call, variant 2: post-halving supply squeeze.

Writes a short English Bitcoin analysis ending in one Christmas Day 2026
price call to /output/entry.txt. Pure stdlib, deterministic, no network.

Thesis: after the April 2024 halving, new supply runs at about 450 BTC
a day while exchange and OTC balances keep shrinking and the December
leverage flush has left funding negative, so a thin market grinds back
toward recent levels even as macro liquidity stays tight.
"""

import os

ENTRY = (
    "Bitcoin trades near $48,100 on 7 Dec 2026, after falling under "
    "$41,000, a near three-year low, in a $4.48B liquidation flush. The "
    "April 2024 halving cut new issuance to "
    "3.125 BTC per block, about 450 BTC a day; 95.8% of the 21M cap "
    "mined. Exchange reserves fell 43,000 BTC in 30 days to 2.85M "
    "BTC; OTC desks hold 150,000 BTC, down from 550,000 in 2022. "
)

ENTRY += (
    "Leverage is flushed: open interest fell 23% from $20.03B on 2 Dec "
    "to $15.45B on 5 Dec, and funding turned negative near -0.011%, so "
    "shorts pay to stay short. Macro is the brake: stablecoins fell "
    "$20.7B in 2026 and the Fed decides rates on 9 Dec. Call: "
    "Bitcoin closes Christmas Day 2026 at $58,000, in a $46,000 to "
    "$64,000 range, 50% confidence. Wrong if BTC closes below $41,000, "
    "funding stays above 0.01% per 8h, or reserves rise two weeks."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
