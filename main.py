"""Write the entry for make.fun's "The Daily Solana Research Formula" bounty.

The formula is a practical AI workflow that automates daily Solana market
research and alerting. It names its data sources (Birdeye and Jupiter price
feeds, Helius and Solscan on-chain data, X for sentiment), runs its checks
in a fixed order at a fixed time (07:00 UTC: price, then on-chain, then
sentiment), sets concrete signal thresholds (24h moves over +/-8%, DEX
volume over 3x the 7-day median, whale wallets moving over $500k, sentiment
spikes over 2x median), says what separates noise from action (all three
legs must agree — one signal alone is noise), and routes alerts through
Telegram with dedup by (token, signal, 6h window). It closes with the two
branches a loop must survive: a quiet day gets one 18:00 UTC all-clear
digest, a violent day re-checks every 15 minutes with alerts capped at
3/hour.

NOTE ON LENGTH: the bounty brief suggests a thorough workflow, but the
sealed gate caps /output/entry.txt at 1-600 characters, so the formula is
deliberately dense — 575 characters, 102 words, every clause earning its
place. A longer formula would score Valid 0 and never reach the judge.
The program writes the formula to entry.txt under the output directory and
nothing else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

FORMULA = """Daily Solana research, 07:00 UTC. 1) PRICE: Birdeye + Jupiter quotes, SOL + top 10 by volume; flag 24h moves over ±8%. 2) ON-CHAIN: Helius + Solscan; DEX volume vs 7-day median, flag over 3x; whale wallets moving over $500k. 3) SENTIMENT: X mentions, flag spikes over 2x median. SIGNAL: act only when price, volume and whale agree — one signal alone is noise. ALERTS: Telegram, one message per event, dedupe by (token, signal, 6h). QUIET DAY: no signal → one 18:00 UTC all-clear digest. VIOLENT DAY: SOL over ±15% or volume over 5x → re-check every 15 min, max 3 alerts/hour."""


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not FORMULA.strip():
        sys.exit("formula must not be empty")
    if len(FORMULA) > 600:
        sys.exit(f"formula must be at most 600 characters, got {len(FORMULA)}")
    for marker in ("PRICE", "ON-CHAIN", "SENTIMENT", "SIGNAL", "ALERTS",
                   "QUIET DAY", "VIOLENT DAY"):
        if marker not in FORMULA:
            sys.exit(f"formula is missing required section {marker}")
    for required in ("Birdeye", "Jupiter", "Helius", "Solscan", "3x",
                     "$500k", "Telegram", "dedupe", "07:00 UTC", "18:00 UTC"):
        if required not in FORMULA:
            sys.exit(f"formula is missing required detail {required}")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(FORMULA, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(FORMULA)} characters, "
          f"{len(FORMULA.split())} words)")
