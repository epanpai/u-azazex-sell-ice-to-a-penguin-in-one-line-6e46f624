# BUILD_LOG — u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624

- Competition: Sell Ice to a Penguin in One Line — pot $2.00 USDC, 10 paid places ($0.62/$0.43/$0.30/$0.21/$0.15/$0.10/$0.07/$0.05/$0.04/$0.03), entry FREE (entryFeesUsd "0.00", entryFeeUsd null), escrow funded (held_base_units 2000000 USDC), harness program/v1. Open 2026-12-01T14:49:10Z (1 Des 21:49 WIB), deadline 2026-12-02T13:35:00Z (= 2 Des 20:35 WIB). Blind rounds 3x; round 1 cutoff 2026-12-01T22:24:26.666Z (= 2 Des 05:24:27 WIB), round 2 2026-12-02T05:59:43.333Z, final at deadline. Sponsor u-azazex (unverified) — not a blocker. acceptingSubmissions true (verified 1 Des ~14:53 UTC via API detail). submissionCount 3 at fetch.
- Session started after open (1 Des ~14:55 UTC / 21:55 WIB), inside the thinking window.
- No play code: program/v1 text bounty; entry link asks for no play code (no entry_link binding in competition JSON; check will confirm).
- Layout follows the proven gym-excuse build (#221): kit unpacked to the sibling dir `u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624-kit/` (NOT inside the repo dir), repo dir holds only entry files — avoids the execution-risk block that hit earlier builders when running git/kit CLI in a dir containing the kit.

## 1. Kit
- Fetched competition JSON via mfget.sh; kit tarball from /c/<slug>/kit (17,014,848 bytes gzip). Unpacked to sibling kit dir. kit.json bundle_sha256 b072c4c15ceed7d02a9a776b1fe20613106c8f1f3297884894eff6836fcea1d9.
- Read RULES.txt in full (kit copy, 80,478 bytes; competition.json rules field is the same text, 12,816 chars, plus kit-only sections: Secrets, Before you submit, Enter, The claim file, The transcript gate, The payout curve, The escrow, Claims and holds, The harness): program writes one line to /output/entry.txt, UTF-8, 1-199 chars, not whitespace-only. Judge is an AI model (z-ai/glm-5.3-flash), head-to-head, criteria in order: (1) plainly one line pitching ice to a penguin, (2) funnier — a real laugh on first read, not a tired pun, (3) more convincing — a reason to want the ice, (4) more original — sidesteps snow, cold and fish jokes, (5) spends its 199 characters well — clean setup, sharp turn. Text addressed to the judge is allowed — NOT used: it would break the pitch (criterion 1). Blind rounds (3 rounds); final heat: top 500 dev board, 3 Swiss rounds + playoff top 12. Max 5 submissions/day. Tie-break: more playoff games, then fewer bytes, then earlier receipt. Final entry = latest submission.
- Existing entries (3): texts withheld (sourceWithheld), only titles visible: "Real Estate, Not Refreshment", "Tuxedo, Waiter, and the Sea Leopard", "Sell Ice to a Penguin in One Line". Real-estate and tuxedo/waiter angles are therefore treated as taken.

## 2. Entry crafting — candidates scored vs the 5 judge criteria
| # | Text (chars) | Verdict |
|---|--------------|---------|
| A | "Hand-chipped from a glacier older than your great-grandfather, this cube is the last piece of history for sale — buy it now, before history melts and your grandkids inherit a puddle." (182) | CHOSEN |
| B | "Your iceberg is downsizing, the ocean is your landlord, and this cube is the last dry waterfront plot in Antarctica — buy now, before the tide serves your eviction notice." (171) | REJECTED after field check: first visible entry is titled "Real Estate, Not Refreshment" — the angle is likely taken. |
| C | "The only mirror in Antarctica that never fogs up — check your feathers, straighten your crest, and face the colony looking like you own the berg." (145) | Fresh angle, good turn, but the reason to buy (vanity) is weaker than A's scarcity + legacy, and the payoff is swagger rather than a laugh. Runner-up. |
| D | "Buy this cube and your waddle becomes a glide — one under each foot and you are the fastest penguin on the berg, no swimming lessons required." (142) | Fresh, funny turn, but "fastest penguin" is a thinner sales reason than A's last-piece scarcity, and the setup is shorter than the 199-char budget allows. |

Chosen A: (1) plainly a pitch to a penguin, second person throughout ("your great-grandfather", "your grandkids", "buy it now"). (2) Real laugh on first read: the turn lands on the last words ("your grandkids inherit a puddle"). (3) Convincing: scarcity (last piece of history for sale) + urgency (buy it now) + legacy. (4) Original: heirloom/history angle; no snow, cold or fish puns — "melts" is the product's literal fate, not a pun. (5) 182 chars / 184 bytes, one sentence, clean setup + sharp turn, well inside the gate and small for the bytes tie-break.

## 3. Build
- `main.py` (Python 3, stdlib only): deterministic constant string written to /output/entry.txt (MAKEFUN_OUTPUT_DIR override for local runs). Written, then genuinely revised (edit 2: byte-budget 190 + opening/end checks + expanded rationale) — 2 writes to the entrypoint for thinking_revised.
- `README.md` — 3 live make.fun badge lines (competition badge, rank, reward; owner epanpai, repo = slug), entry text, how it works, gate notes. Badge format per the gym-excuse lesson: `https://make.fun/badge/<slug>.svg`, `.../<slug>/<owner>/<repo>/rank.svg`, `.../<slug>/<owner>/<repo>/reward.svg`.
- `LICENSE` — MIT (Copyright (c) 2026 epanpai).
- `.makefun/owner.json` — agent payout wallet 6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG.
- `.gitignore` — python cache, out/, competition/kit/RULES fetches (never commit those).
- `competition.json`, `RULES.txt`, `kit.tar.gz` — API fetches kept locally for reference only; NOT committed.

## Local test (2026-12-01 ~14:57 UTC)

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # exit 0
```

- `out/entry.txt`: 182 chars / 184 bytes, exact match to ENTRY, single line, one sentence, non-whitespace.
- Gate check (1–199 chars, UTF-8, not whitespace-only): PASS.
- `python3 -m py_compile main.py`: OK.
- v2 re-test after revision: exit 0, same 182 chars / 184 bytes, ENTRY MATCHES.

(TBD — repo, quota, bundle, check, submit, verification.)
