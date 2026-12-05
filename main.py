"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact Bitcoin price call plus one sentence of reasoning to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $42,850: the slide from $52,900 keeps "
    "bleeding after the $3.9bn wipeout, $43,000 gives way, and no bid wall "
    "is rebuilt below the broken $44,000 support."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    tmp = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(tmp, 0o644)
    os.replace(tmp, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
