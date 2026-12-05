"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: one exact Bitcoin price
call for the Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07
(the day after the 2026-12-06 entry deadline), plus one sentence of reason.

Anchor (checked 2026-12-05, ~16:19 UTC): Binance BTC/USDT $42,452.33,
after a flash crash to ~$41,541 that liquidated ~$3.7B of leveraged longs
(Finnhub / Reuters / BitKan, 2026-12-05). Call: $44,000 — a bounce off the
crash low as forced selling exhausts and dip buyers step back in.
"""

import os

LINE = (
    "$44,000. After today's flash crash to $41,541 flushed $3.7B of leveraged "
    "longs, forced selling is exhausted and dip buyers defend the low, so BTC "
    "grinds back toward $45,000 into tomorrow's close."
)


def main():
    # Self-check gate: the entry must be non-blank, a single line, and
    # at most 280 characters, or the run fails loudly instead of shipping
    # an invalid entry.
    if not LINE.strip():
        raise SystemExit("entry line is blank")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if len(LINE) > 280:
        raise SystemExit(f"entry line is {len(LINE)} chars, over the 280 cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
