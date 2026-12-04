#!/usr/bin/env python3
"""Bitcoin price forecast for the Saturday, December 5, 2026 close.

Research (Friday, December 4, 2026, morning WIB; Binance / CoinGecko /
press reports): Bitcoin crashed ~11% on December 3 on US quantum-encryption
warnings, flushing from ~$59,500 to a low of ~$50,900 -- its weakest since
August 2024 -- with ~$2.64B of liquidations, then reclaimed ~$53,000.
Sentiment is extreme fear and spot ETF flows are still negative.

Call: the flush found buyers at the August-2024 low, so the next leg is a
partial retracement bounce, not a straight continuation down. The target is
the 38.2% Fibonacci retracement of the $59,500 -> $50,900 drop, rounded to
the nearest $100. The program writes the forecast to /output/entry.txt
(1-280 chars, per the bounty gate) and prints it.
"""

import os
import sys

# --- Researched market facts (Friday, December 4, 2026) -------------------
PRE_FLUSH_LEVEL = 59_500   # USD, level Bitcoin held before the Dec 3 flush
FLUSH_LOW = 50_900         # USD, Dec 3 intraday low (Aug-2024 low area)
RECLAIMED_LEVEL = 53_000   # USD, level reclaimed on Dec 4 morning
RESISTANCE = 55_000        # USD, cap: round level + heavy supply above
INVALIDATION = 50_900      # USD, a close below this breaks the call
NEXT_SUPPORT = 48_000      # USD, neckline projection if invalidation hits
RETRACEMENT = 0.382        # 38.2% Fibonacci retracement of the flush
LIQUIDATIONS_B = 2.64      # USD billions liquidated in the Dec 3 flush
DROP_PCT = 11              # percent, Dec 3 peak-to-trough fall
TARGET_DATE = "Sat Dec 5, 2026"


def predict_close() -> int:
    """38.2% retracement of the flush, rounded to the nearest $100."""
    target = FLUSH_LOW + RETRACEMENT * (PRE_FLUSH_LEVEL - FLUSH_LOW)
    return int(round(target / 100.0) * 100)


def build_forecast(price: int) -> str:
    return (
        f"Bitcoin closes {TARGET_DATE} at ${price:,}. "
        f"The Dec 3 quantum-fear flush to ${FLUSH_LOW:,} (-{DROP_PCT}%, "
        f"${LIQUIDATIONS_B}B liquidated) held the Aug-2024 low "
        f"and reclaimed ${RECLAIMED_LEVEL:,}; "
        f"its 38.2% retracement targets ${price:,}, "
        f"ETF outflows cap it under ${RESISTANCE:,}. "
        f"Invalid on a close under ${INVALIDATION:,}, then ${NEXT_SUPPORT:,}."
    )


def main() -> int:
    price = predict_close()
    text = build_forecast(price)
    if not (1 <= len(text) <= 280):
        print(f"forecast is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
