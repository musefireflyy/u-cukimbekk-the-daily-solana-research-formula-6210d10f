#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the daily Solana market-research + alerting workflow formula to
/output/entry.txt. Deterministic, offline, no network, no secrets.
The formula is written verbatim; the program only validates its length.
"""

import os

FORMULA = (
    "06:00 UTC daily. 1) PULL: Helius webhooks, Birdeye OHLCV, Jupiter "
    "quotes, Dexscreener pairs, Dune SOL flows, LunarCrush sentiment to "
    "Postgres via cron. 2) SCORE: GPT-4o-mini ranks movers; flag SOL "
    "+/-5%/1h, volume >3x 7d avg, new-pair liq >$50k, whale tx >$500k, "
    "funding <-0.05%. 3) ALERT: Telegram bot posts cards; PagerDuty only "
    "if 2+ flags coincide; dedupe (token,signal) 6h; quiet 00-06 UTC "
    "unless SOL +/-10%. 4) LOG: alerts + outcomes to Sheets; weekly "
    "backtest drops <55% signals. Helius 10r/s, Birdeye 60s cache, "
    "retry x3 exp backoff; missing feed -> stale-flag + Slack #ops, "
    "never silent."
)


def main() -> None:
    text = FORMULA
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
