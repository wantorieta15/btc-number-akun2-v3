#!/usr/bin/env python3
"""Call the Bitcoin number -- Akun 2, v3. Fade-under-the-high call.

Entry (259 characters, 1-280 gate):

    Bitcoin $44,400 at 00:00 UTC on 8 December 2026 because the $4,536
    rally from the $40,811 low to the $45,347 high already faded $321 and
    stalls under that high, so price drifts $626 below the $45,026 spot
    as nobody chases into the Fed meeting on 8-9 December.

Live anchors (Coinbase, 6 Dec 2026 11:36 UTC / 19:36 WITA):
- Spot $45,025.61 (api.coinbase.com/v2/prices/BTC-USD/spot), named in
  the text as the $45,026 spot so the fade and the drift are checkable
  inside the text itself: 45,347 - 45,026 = $321 and 45,026 - 44,400
  = $626, both exact. The stats endpoint's "last" $44,973.11 is a
  different feed at a different instant and is NOT used in the text;
  only the spot anchors the numbers.
- 24h stats (api.exchange.coinbase.com/products/BTC-USD/stats):
  high $45,346.80, low $40,810.66, last $44,973.11.
- Range = 45,346.80 - 40,810.66 = $4,536.14, so $4,536.
- Fade from the high = 45,346.80 - 45,025.61 = $321.19, so $321.
- Drift below spot = 45,025.61 - 44,400 = $625.61, so $626.
- Fed FOMC meets 8-9 December 2026.

Why this call, and why it differs from v2 ($43,100, 261 chars,
R2 #582, score 473.281) and v1 ($42,900, 247 chars, R1 #1357,
score 434.580):
- v2 pinned the range midpoint ($43,099) with a 5 Dec low and a
  Binance US high that are now stale. v3 re-anchors on the tape as
  it stands at build time: the rally, the high, the fade and the
  spot are all from one fresh Coinbase read, so every number in
  the text can be checked in one pass.
- The direction is a fade, not a breakout and not a midpoint pin:
  the call sits $626 BELOW spot, because price already faded $321
  off the $45,347 high and stalls under it, and nobody chases a
  high two days before the Fed meets on 8-9 December.
- No invented figures: every anchor above comes from the live
  tape. Clearly different from v2 (SequenceMatcher 0.386) and v1
  (0.300), and from the Account 1 v2 call ($46,200, breakout).

Gate: UTF-8 text, 1-280 characters, one claim + one sentence of
reasoning. Pure stdlib. Writes directly to <out>/entry.txt (no temp
file + rename), mode 0644.
"""

import os

ENTRY = (
    "Bitcoin $44,400 at 00:00 UTC on 8 December 2026 because the $4,536 "
    "rally from the $40,811 low to the $45,347 high already faded $321 "
    "and stalls under that high, so price drifts $626 below the $45,026 "
    "spot as nobody chases into the Fed meeting on 8-9 December."
)

MAX_CHARS = 280
EXPECTED_NUMBERS = ("$44,400", "$4,536", "$40,811", "$45,347", "$321", "$626", "$45,026")


def check_numbers(text):
    """Every checkable anchor must be present, verbatim."""
    for number in EXPECTED_NUMBERS:
        if number not in text:
            raise ValueError("missing anchor: %s" % number)


def check_shape(text):
    """Gate the form: length, one line, claim + because-reasoning."""
    if not text or text != text.strip():
        raise ValueError("empty or padded entry")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over %d" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if "\u2014" in text:
        raise ValueError("no em-dash")
    if not text.startswith("Bitcoin $44,400 at 00:00 UTC on 8 December 2026"):
        raise ValueError("definite price + moment missing")
    if "because" not in text or "Fed meeting on 8-9 December." not in text:
        raise ValueError("reasoning clause or closing anchor missing")


def validate(text):
    """Run every gate, then return the text unchanged."""
    check_shape(text)
    check_numbers(text)
    return text


def write_entry(text, out_dir):
    """Write text straight to entry.txt (mode 0644), then read it back."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("entry.txt differs from the validated text")
    return path


def main():
    text = validate(ENTRY)
    path = write_entry(text, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
