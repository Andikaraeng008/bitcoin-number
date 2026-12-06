#!/usr/bin/env python3
# Call the Bitcoin Number — one-liner entry for make.fun (program/v1).
# Deterministic: writes the exact entry text to /output/entry.txt.
# Stdlib only, no network, no clock, no randomness, no file reads.
# Entry text is the approved answer, written verbatim (no trailing newline).
import os

ENTRY = "$43,900. Capitulation flushed BTC to $40,800 on Dec 5 before dip-buyers reclaimed $44,000, so $43,900 is the market catching its breath between forced selling and the first real bid."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
