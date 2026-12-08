"""Prediction: Solana's Lowest Price in the Next 24 Hours — make.fun entry.

Writes one line predicting Solana's lowest price over the next 24 hours to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set).

The prediction names one exact level — $58.40, just below the verified
$58.63 overnight low — and a concrete reason: the price retests that low
and slips just under it before buyers step in. One number, no range,
no hedge, a position a trader can act on.

Python standard library only, deterministic, no network access.
"""

import os
import sys

PREDICTION = (
    "SOL bottoms at $58.40 \u2014 it retests the $58.60 overnight low "
    "and slips just under it before buyers step in."
)


def main() -> int:
    # Validate the line before writing anything.
    if not PREDICTION:
        print("error: prediction line is empty", file=sys.stderr)
        return 1
    if "\n" in PREDICTION or "\r" in PREDICTION:
        print("error: prediction must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(PREDICTION) <= 180:
        print(
            "error: prediction must be 1-180 characters, got %d" % len(PREDICTION),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PREDICTION + "\n")

    # Verify what was written: read it back and confirm it is byte-identical
    # to the prediction line (plus the single trailing newline), so a silent
    # write failure or encoding surprise can never ship a wrong entry.
    with open(output_path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != PREDICTION + "\n":
        print("error: entry.txt does not match the prediction line", file=sys.stderr)
        return 1
    if not 1 <= len(written.rstrip("\n")) <= 180:
        print("error: verified entry length out of range", file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(PREDICTION), output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
