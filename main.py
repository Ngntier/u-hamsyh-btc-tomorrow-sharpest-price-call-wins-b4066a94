"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two-sentence BTC call for tomorrow (9 Dec 2026) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Researched live on 8 Dec 2026 (morning WIB): BTC ~$47,100-47,800 after
bouncing from Saturday's $40,800 low (lowest since Jan 2024) on the
OpenAI/Anthropic statement that the quantum-crypto findings pose no
immediate threat and a BlackRock/Coinbase/Fidelity-backed quantum-resistant
signature plan. The Fed's final 2026 meeting opens today; a 25bp hike to
4.00-4.25% is ~95% priced in (CME FedWatch), so the decision lands
Wednesday 9 Dec with the dot plot and Chair Warsh's press conference as
the real volatility trigger. Deeply oversold (14-day RSI under 20,
derivatives open interest down $3.65B, $1.8B of ETF outflows last week):
a hike with no hawkish surprise extends the relief rally.

Deterministic: the call is a fixed researched string; no network, no
clock, no randomness at runtime.
"""

import os

ENTRY = (
    "Tomorrow BTC pushes to $50,000 as Wednesday's Fed decision delivers "
    "the 25bp hike markets have already priced in at 95%, extending the "
    "oversold rebound from Saturday's $40,800 low. A daily close below "
    "$45,000 kills the call."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
