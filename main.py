#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one deterministic entry text (565 chars, within the 1-600 gate)
to /output/entry.txt. No network, no randomness, no clock: the same
bytes come out on every run.
"""

import os

# The entry text is the fixed bounty deliverable (565 chars, within the
# 1-600 gate). It must stay byte-identical across revisions: edit the
# code around it, never this literal.
ENTRY = (
    "DAILY SOLANA RESEARCH FORMULA, 06:00 UTC.\n"
    "1. INGEST: CoinGecko/Birdeye prices+volume; Helius + Solscan on-chain "
    "(new mints, whales, DEX volume); LunarCrush + X sentiment.\n"
    "2. SCORE: GPT-4o-mini scores tokens 0-100: momentum, liquidity, "
    "holders, sentiment; flag score>=70, 24h vol>$500k, liquidity>$200k.\n"
    "3. ALERT: Telegram #solana-desk; max 1/token/6h (dedupe mint+signal "
    "hash, SQLite); digest 18:00 UTC; spike >15%/1h = instant re-run.\n"
    "4. GUARDRAILS: 429 -> backoff x3; cache last snapshot 24h; missing "
    "feed -> skip + page #alerts-ops; cost cap $5/day; fail loudly."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
OUTPUT_DIR = os.path.dirname(OUTPUT_PATH)


def main() -> None:
    if OUTPUT_DIR:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
