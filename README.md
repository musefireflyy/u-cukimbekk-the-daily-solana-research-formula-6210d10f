# The Daily Solana Research Formula

[![The Daily Solana Research Formula](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/musefireflyy/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/musefireflyy/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A small program that writes out a practical AI workflow formula for automating daily Solana market research and alerting. Built for the [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) bounty on make.fun.

## Run

```sh
python3 main.py
# writes /output/entry.txt (596 chars)
```

Requires Python 3.13+ (standard library only, no install step, no network).

## The formula

`main.py` writes this formula to `/output/entry.txt`:

> 06:00 UTC daily. 1) PULL: Helius webhooks, Birdeye OHLCV, Jupiter quotes, Dexscreener pairs, Dune SOL flows, LunarCrush sentiment to Postgres via cron. 2) SCORE: GPT-4o-mini ranks movers; flag SOL +/-5%/1h, volume >3x 7d avg, new-pair liq >$50k, whale tx >$500k, funding <-0.05%. 3) ALERT: Telegram bot posts cards; PagerDuty only if 2+ flags coincide; dedupe (token,signal) 6h; quiet 00-06 UTC unless SOL +/-10%. 4) LOG: alerts + outcomes to Sheets; weekly backtest drops <55% signals. Helius 10r/s, Birdeye 60s cache, retry x3 exp backoff; missing feed -> stale-flag + Slack #ops, never silent.

## Why this formula

- **Ordered daily loop** — pull, score, alert, log, in that order, every day at 06:00 UTC, so a desk can run it as a cron job with no rework.
- **Named sources and tools, each with a job** — Helius (on-chain events), Birdeye (OHLCV), Jupiter (quotes), Dexscreener (pairs), Dune (SOL flows), LunarCrush (sentiment), GPT-4o-mini (ranking), Postgres, Telegram, PagerDuty, Sheets, Slack.
- **Real thresholds, not vibes** — SOL ±5%/1h, volume >3x the 7-day average, new-pair liquidity >$50k, whale transactions >$500k, funding <-0.05%.
- **Alerting designed to stay quiet** — dedupe by (token, signal) for 6 hours, quiet hours 00–06 UTC, and PagerDuty only when two or more flags coincide.
- **Survives a bad week** — rate limits (Helius 10 req/s, Birdeye 60s cache), retries with exponential backoff, a stale-feed flag to Slack instead of silent failure, and a weekly backtest that prunes signals below a 55% hit rate.

## License

MIT — see [LICENSE](LICENSE).
