"""The Daily Solana Research Formula — make.fun entry.

A practical AI workflow formula that automates daily Solana market research
and alerting as ordered steps: a daily 07:00 UTC loop that pulls named
sources, scores tokens against named thresholds, alerts on Telegram and
Discord with dedup and a cooldown, and handles rate limits, caching and
retries. Writes the formula to the output file.
"""

import os
import shutil

TEXT = (
    "Daily 07:00 UTC: 1) Pull Dexscreener trending, Birdeye top movers, "
    "Helius on-chain flows, Jupiter volume, and X/Discord sentiment. "
    "2) Score each token: 24h volume over $500k, holder growth over 5%, "
    "liquidity locked \u2014 pass needs 2 of 3. "
    "3) Alert on Telegram and Discord only on new passes or moves over 20%; "
    "dedupe by mint, 6h cooldown, daily digest 18:00 UTC. "
    "4) Log every alert with its outcome; weekly, prune rules under a 40% "
    "hit rate. Back off on rate limits, cache prices 60s, retry once."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the dir itself,
    # so a stale entry from a previous run cannot survive into this one.
    # The directory itself is left in place, exactly as the harness expects.
    for entry in os.listdir(out_dir):
        path = os.path.join(out_dir, entry)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    assert 1 <= len(TEXT) <= 600, "entry must be 1-600 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
