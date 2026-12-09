"""ETH Tomorrow: Sharpest Price Call Wins — entry program.

Competition: u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4
Bounty: https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4

Judge brief (what the call must do):
  1. State a direction, ONE key catalyst, and an EXACT invalidation level
     (a specific price, no range, no approximation) for ETH, next trading day.
  2. Commit to one direction in one or two sentences — no hedging, no both sides.
  3. Keep direction, catalyst and invalidation consistent with each other.

Price reference at build time (09 Dec 2026, ~07:10 WIB, CoinGecko):
  ETH $1,430.03, down 1.00% in 24h.
  BTC ~$47,400, down ~20% over the past week, 24h low $46,191;
  traders expect the Federal Reserve to raise rates on Wed 09 Dec 2026.
  The call is bearish: the Fed hike today crushes risk appetite, so ETH
  slides under the round $1,400 level tomorrow. Invalidation $1,455 sits
  ~1.7% above the reference price: a genuine rally through it would prove
  the bearish call wrong. The invalidation is deliberately tight — close
  enough to spot that the call is genuinely falsifiable tomorrow, not a
  free option on a far-away level.

Gate: /output/entry.txt must be UTF-8 text of 1-240 characters,
not whitespace-only. This program writes the call, reads it back,
verifies it byte-for-byte, and enforces the gate, exiting non-zero
on any failure.
"""

import os
import sys

CALL = (
    "ETH falls below $1,400 tomorrow as today's Fed rate hike crushes "
    "risk appetite across crypto. Wrong if ETH trades above $1,455."
)

MIN_LEN = 1
MAX_LEN = 240


def main() -> int:
    # Prefer the grader's /output; fall back to a local ./output dir.
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")

    # Gate on the call itself before writing.
    if not (MIN_LEN <= len(CALL) <= MAX_LEN):
        print(f"FAIL: call is {len(CALL)} chars, must be {MIN_LEN}-{MAX_LEN}", file=sys.stderr)
        return 1
    if not CALL.strip():
        print("FAIL: call is whitespace-only", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CALL)

    # Read back and verify byte-for-byte.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != CALL:
        print("FAIL: written entry does not match the call byte-for-byte", file=sys.stderr)
        return 1
    if not (MIN_LEN <= len(written) <= MAX_LEN) or not written.strip():
        print("FAIL: written entry fails the 1-240 char gate", file=sys.stderr)
        return 1

    print(f"OK: wrote {len(written)} chars to {path}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
