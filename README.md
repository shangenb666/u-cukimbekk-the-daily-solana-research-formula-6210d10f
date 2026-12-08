# u-cukimbekk-the-daily-solana-research-formula-6210d10f

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/shangenb666/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/shangenb666/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market research and alerting. Every day at 07:00 UTC it runs three checks in order: price (Birdeye + Jupiter quotes for SOL and the top 10 by volume, flag 24h moves over ±8%), on-chain (Helius + Solscan, DEX volume over 3x the 7-day median, whale wallets moving over $500k), and sentiment (X mentions, spikes over 2x median). A signal only counts when price, volume and whale agree — one leg alone is noise, which is what keeps the loop from crying wolf on a quiet Sunday. Alerts go to Telegram, one message per event, deduped by (token, signal, 6h) so the same event never pages twice. A quiet day ends with a single 18:00 UTC all-clear digest; a violent day (SOL over ±15% or volume over 5x) re-checks every 15 minutes with alerts capped at 3/hour.

> "Daily Solana research, 07:00 UTC. 1) PRICE: Birdeye + Jupiter quotes, SOL + top 10 by volume; flag 24h moves over ±8%. 2) ON-CHAIN: Helius + Solscan; DEX volume vs 7-day median, flag over 3x; whale wallets moving over $500k. …"

The program writes the full formula (575 characters, 102 words) to `entry.txt` in the output directory. It is deliberately that dense: the sealed gate caps `entry.txt` at 600 characters, so a longer formula would score Valid 0 and never reach the judge.

## Run it

```sh
python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=xt6z1twn&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
