"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact Bitcoin price call plus one sentence of reasoning to
/output/entry.txt. Stdlib only, deterministic, no network.

Grounding (live data at build time, 6 December 2026):
- Hyperliquid BTC mid price: $43,414.5 — the call at $42,850 sits just
  below the live mid, extending the slide rather than reversing it.
- CoinGecko daily closes: $52,885.58 on 4 Dec -> $45,365.09 on 5 Dec
  -> $43,328.49 on 6 Dec — a $9.5k two-day flush, so the slide from
  $52,900 is real, not a one-candle wick.
- $44,000 support broke on the way down and no bid wall was rebuilt
  below it; $43,000 is the next level the market has to defend, and
  the $3.9bn wipeout (liquidations + deleveraging) drained the buyers
  who would normally rebuild it.

The write is verified end to end: the text is validated as UTF-8
before writing, the file is written atomically via os.replace, and
after the replace the file is read back and checked byte-for-byte
against the entry text with its mode confirmed as 0644.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $42,850: the slide from $52,900 keeps "
    "bleeding after the $3.9bn wipeout, $43,000 gives way, and no bid wall "
    "is rebuilt below the broken $44,000 support."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")
TMP_PATH = os.path.join(OUT_DIR, ".entry.txt.tmp")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    text = ENTRY
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"

    # (1) Explicit UTF-8 encode validation: the entry must round-trip
    # through UTF-8 cleanly before anything touches the disk.
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry is not valid UTF-8"

    with open(TMP_PATH, "wb") as f:
        f.write(encoded)
    os.chmod(TMP_PATH, 0o644)
    os.replace(TMP_PATH, OUT_PATH)

    # (2) Verification read-back: re-read the final path and confirm
    # the contents are byte-identical to the entry and the mode is 0644.
    with open(OUT_PATH, "rb") as f:
        written = f.read()
    assert written == encoded, "entry.txt contents differ from ENTRY"
    assert written.decode("utf-8") == text, "entry.txt is not the entry text"
    mode = os.stat(OUT_PATH).st_mode & 0o777
    assert mode == 0o644, f"entry.txt mode is {oct(mode)}, expected 0644"

    print(f"wrote {len(text)} chars to {OUT_PATH} (mode 0644, verified)")


if __name__ == "__main__":
    main()
