# PROJECT_MEMORY — STONK (private mirror of Docs/PROJECT_STATE.md)

Last updated: 2026-12-03T05:55:00Z / 11:40 NPT

## Current gate
GATE 000 (Research Lock): research complete, verdict PASS_WITH_CONDITIONS; **published to both repos 2026-12-03 (05:12–05:55 UTC)**; status **WAITING_ARCHITECT_REVIEW**. No engine code until Gate 001 approval. Repos: github.com/tool72826/Docs (public audit surface) + github.com/tool72826/Stonk (private — this repo; GitHub displays the contract name STONK as "Stonk").

## Blockers
1. ~~Repo creation (403 on create_repository — integration lacks repo-creation scope)~~ RESOLVED 2026-12-03: user created both repos manually; staged bundle pushed as initial content (commits below).
2. Web research budget (15 calls/session) exhausted: literature verification + primary-source fetches (NEPSE notice, SEBON directive text, Finance Act 2083/Gazette/IRD, CDSC bylaws, NepseUnofficialApi / NepseAPI-Unofficial, NepseAlpha export, NRB endpoints) queued for next session.

## Commits (Gate 000 delivery, 2026-12-03, branch `main` both repos)
| ID | Repo | Commit SHA | Content |
| --- | --- | --- | --- |
| d1 | Docs | `7e865b0a5e24f75a116759c222d06464ae11653488792614a9497b7f8bf85654` | README.md (repo init; published status) |
| d2 | Docs | `8d01243a85545b427f064d8aa0b839390b59f05865bf6ac208029c4958bdee40` | source_register.csv + RESEARCH_LOCK.md |
| d3 | Docs | `ae9ff1886027fd7d0091a8bd48429d26b456ebdc3731914bf278553d8acfbbf1` | research/{verified_facts, conflicts, cost_tax_model, regulatory_timeline, data_source_inventory}.md |
| d4 | Docs | `5aabe57f8c7bba8dbfb7d8ebf9bc7250fde7030f2456c389cb75ca2f72b7539f` | research/literature/×2 + architecture/ + safety/ + decisions/ |
| s1 | Stonk | `09345543c2b98f5c2f8e0c0449fb0893e0e97fbd513ca1f2ed234b90200c0e69` | README.md + .gitignore (repo init) |
| d5 | Docs | see delivery report | review/gate-000/review_pack.md + PROJECT_STATE.md + review/gate-000/MANIFEST.md |
| s2 | Stonk | (this commit) | PROJECT_MEMORY.md mirror |

d5/s2 SHAs cannot appear inside their own commits — they are recorded in the delivery report and will be logged at next session start (Docs/PROJECT_STATE.md §Commits is authoritative).

## Key resolved facts (details in Docs)
- Mon–Fri week from 2026-04-06 (was Sun–Thu); sessions 10:30–11:00 pre-open / 11:00–15:00 continuous.
- Band ±15% and circuit breakers (5% first-2h → 15-min halt; 8% → day close) from 2026-04-20 (band was ±10%).
- T+2 stands. Intraday/short/SLB/margin not live (draft regs 2083 out 2026-11-05).
- CGT (resident individuals, listed): 5/7.5 (≤2026-07-16) → 7.5/10 (07-17..09-21) → 5/3.75 (≥09-22); final tax; WACC basis; oldest lots first.
- Commission split 79.4/20/0.6; SEBON fee 0.015% both sides; DP Rs 25/scrip/transfer day. Commission schedule CONFLICTED (C-02): 0.40/0.37/0.34 vs 0.36/0.33 — resolve at Gate 002 (interim: higher schedule).
- Aug 2026 SEBON directive suspends AI-based order entry; no official TMS API → decision support + human tickets only (hard constraint).

## Scope (fixed by contract, ratified by findings)
Long-only + cash; T+2; human tickets only; backtester = single source of truth; effective-dated configs for all regime-dependent values; contextual bandit → offline constrained RL (Gate 006+); LLM = features only.

## Next steps
1. ARCHITECT verdict on Docs review/gate-000/review_pack.md (relayed via USER).
2. GLM: queued verification queries (literature + primary sources); commit deltas to Docs.
3. Gate 001 on approval: skeleton + CI, reachability tests only, branch gate/001-skeleton.

## Do-not-build (see Docs/RESEARCH_LOCK.md)
No src/ code; no order automation; no data pipelines pre-Gate-002-audit; no RL; no corporate-action adjustment logic (formula UNKNOWN); no hard-coded commission/CGT values (effective-dated configs only).
