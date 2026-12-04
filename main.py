#!/usr/bin/env python3
"""Bitcoin price prediction entry for make.fun.

Writes one short forecast to entry.txt: a specific Bitcoin price in US
dollars for the close of December 6, 2026 (the day after entries close),
plus brief reasoning. Stdlib only, no network access.

Forecast, grounded 2026-12-04 ~10:40 CST: BTC trades near $52,800 after a
sharp Dec 3-4 flush from about $59,500 to an intraday low near $50,730,
driven by US quantum-encryption warnings and about $2.6B of liquidations.
The Dec 3 close was near $51,956. The call is a partial retracement of
that flush: 38-50% of the $59,500 -> $50,730 drop lands at $54,100-$55,100,
so $54,500 is the midpoint. Invalidation is a fresh break of $50,700,
which would open $48,000.
"""

import os
import sys

# The entry text: one definite price for the Dec 6 close, concrete
# reasoning that chains to the number, and the invalidation level.
ENTRY_TEXT = (
    "Bitcoin closes Dec 6 at $54,500. "
    "The Dec 3-4 flush from $59,500 to $50,730 on quantum warnings "
    "and $2.6B liquidations cleared leveraged longs; "
    "BTC now holds near $52,800. "
    "A 38-50% retracement of the drop is $54,100-$55,100. "
    "Wrong if $50,700 breaks; then $48,000."
)


def resolve_output_dir(argv):
    """Output dir: argv[1] if given, else /output when it exists, else ./output."""
    if len(argv) > 1:
        return argv[1]
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def validate_entry(text):
    """Check the entry before writing: it must carry a dollar price and at
    least one reasoning sentence, and stay inside the 1-280 char gate."""
    assert "$" in text, "entry has no dollar price"
    assert "." in text, "entry has no reasoning sentence"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry is blank"
    return True


def main(argv):
    print("[bitcoin-prediction] writing entry.txt")
    print("[bitcoin-prediction] validating entry text")
    validate_entry(ENTRY_TEXT)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"[bitcoin-prediction] wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
