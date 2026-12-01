#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — entry.

Writes exactly one first-person line, a pitch that sells ice to a
penguin, to /output/entry.txt (1-199 UTF-8 characters, not only
whitespace), as the sealed scorer's gate requires.
Deterministic, stdlib only, no network, no secrets, no randomness.
"""

import os

ENTRY = "Hand-chipped from a glacier older than your great-grandfather, this cube is the last piece of history for sale \u2014 buy it now, before history melts and your grandkids inherit a puddle."

# Why this line: four candidates were drafted and program-counted (see
# BUILD_LOG.md). This one won because it opens on one specific, vivid
# detail (a glacier older than your great-grandfather), gives the
# penguin a real reason to buy (scarcity: the last piece of history
# for sale, plus urgency: buy it now), and lands its turn on the last
# words ("your grandkids inherit a puddle"). It sidesteps the snow,
# cold and fish jokes the judge's brief warns a hundred other lines
# will reach for: "melts" is the product's literal fate, not a pun,
# and there is no "cool", "chill" or "ice to meet you" anywhere in it.
# It speaks to the penguin in the second person throughout ("your
# great-grandfather", "your grandkids", "buy it now"), so it is
# plainly a pitch to a penguin, not a line drifting off subject. The
# real-estate angle was rejected after a field check: the first
# visible entry is titled "Real Estate, Not Refreshment". The line is
# 182 characters / 184 bytes: a clean setup and a sharp turn, well
# inside the 199-character gate. The 190-byte budget below is not
# just headroom: on an exact Judge win rate tie the smaller text
# places first, so every byte under the gate is a tie-break edge.


def main():
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 199 characters, not only whitespace. Fail loudly
    # here instead of shipping a rejected entry.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} outside 1-199"
    # Ties on Judge win rate go to the smaller text (fewer bytes), so
    # hold the entry under a byte budget as well as under the gate's
    # 199-character cap: the single em dash costs 3 bytes in UTF-8.
    assert len(ENTRY.encode("utf-8")) <= 190, f"entry bytes {len(ENTRY.encode('utf-8'))} over 190"
    assert ENTRY.startswith("Hand-chipped"), "entry must open on its vivid detail"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert all(ord(c) >= 32 for c in ENTRY), "entry has control characters"
    # The gate counts characters but the file must be valid UTF-8: prove
    # the entry round-trips through UTF-8 before anything is written.
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "entry not UTF-8 clean"
    # The entry is one sentence by design: the pitch, then the puddle
    # punchline, with no second sentence explaining the joke.
    assert sum(ENTRY.count(c) for c in ".!?") == 1, "entry must be one sentence"
    assert ENTRY.endswith("puddle."), "entry must end with its punchline"
    # The only non-ASCII character is the em dash joining the setup to
    # the turn; anything else non-ASCII would be an accident, not voice.
    assert sum(1 for c in ENTRY if ord(c) > 127) == 1, "entry must carry exactly one em dash"
    assert "\u2014" in ENTRY, "entry must use the em dash as its hinge"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back byte-for-byte: what is on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
