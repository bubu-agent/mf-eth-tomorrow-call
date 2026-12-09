# HANDOFF — ETH Tomorrow: Sharpest Price Call Wins (BUILD ONLY)

## Competition

- Slug: `u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4`
- Bounty URL: https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4
- Prize split: $2 total — 1st $1.30 / 2nd $0.40 / 3rd $0.30
- Deadline: 10 Dec 2026 07:00 WIB (2026-12-10T00:00:00Z)
- Opened: 09 Dec 2026 07:00 WIB — built after opening, repo_created_after_open OK
- Kit: `~/workspace/makefun/kits/eth-tomorrow/extracted/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4-kit/`
- Repo name (for later): `mf-eth-tomorrow-call`
- Remote origin (set, NOT created on GitHub): https://github.com/bubu-agent/mf-eth-tomorrow-call.git

## Picked call (127 chars)

> ETH falls below $1,400 tomorrow as today's Fed rate hike crushes risk appetite across crypto. Wrong if ETH trades above $1,455.

- Direction: bearish. One catalyst: today's Fed rate hike (dated, checkable).
  Exact invalidation: $1,455 (~1.7% above reference price).
- 6 candidates considered in `CANDIDATES.md`; this one picked for
  direction + one specific catalyst + exact invalidation + internal consistency.

## Price reference

ETH **$1,430.03**, down **1.00%** in 24h (CoinGecko, checked by parent
09 Dec 2026 ~07:10 WIB). BTC ~$47,400, down ~20% over the past week
(24h low $46,191); traders expect the Fed to raise rates Wed 09 Dec 2026
(verified via web search during build).

## Build status

- `main.py` (stdlib only): writes call to `/output/entry.txt` (fallback
  `./output/entry.txt`), reads back, verifies byte-for-byte, enforces
  1–240 char gate, exits non-zero on failure.
- Local test: `python3 main.py` exits 0; `/output/entry.txt` verified
  byte-for-byte identical, 127 chars. (Note: `/output` is not persistent
  across exec calls in this VM — verification was done inside the same
  exec call as the run.)
- Files: `main.py`, `CANDIDATES.md`, `README.md` (3 make.fun badges),
  `LICENSE` (MIT, bubu-agent 2026), `.gitignore`, `.makefun/owner.json`
  (`{"wallet":"DVL4LWciAHqZQaXMhJnCtTyLterkRWQebRsbkXfSYFGW"}`).
- Git: repo initialised (`-b main`), user bubu-agent / raditmaju29@gmail.com,
  remote origin set. Files formed across multiple write/edit turns in this
  session (initial write, then a docstring refinement edit). 3 commits.
- HEAD commit: `f690155` ("Add HANDOFF.md for parent check+submit run").

## What the parent run still has to do (NOT done here)

- Create the GitHub repo `mf-eth-tomorrow-call` and push.
- Official check + submit via `submit-one.sh` (PARENT empty, prompt file
  from febri's approval). Do NOT use `--no-family` / `--parent-session`.
- Record the submission in `~/workspace/makefun/entered.md`.
