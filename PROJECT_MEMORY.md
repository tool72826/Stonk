# PROJECT_MEMORY — STONK (private mirror of Docs/PROJECT_STATE.md)

Last updated: 2026-12-03T10:32:00Z / 16:17 NPT (GitHub server time; s4 commit timestamp is the cross-check anchor)

## Current gate
GATE 000 (Research Lock): research complete, verdict PASS_WITH_CONDITIONS; **published to both repos 2026-12-03 (05:12–06:24 UTC / 10:57–12:09 NPT)**. **Architect verdict (relayed by USER 2026-12-03, est. ~10:00 UTC / ~15:45 NPT — bracketed by commits d6 06:24:43Z and d7 10:11:23Z): revision round R1, fixes R1.1–R1.6 — BLOCKED / WAITING_R1_SPEC: the fix list was lost in the session context handoff and exists nowhere GLM can read (evidence: Docs PROJECT_STATE.md Blockers #3); verbatim re-paste requested from USER.** Per Workflow Amendment v2.1 (Docs decisions/decisions.md ADR-0008): no engine code before APPROVED relayed by USER; no Gate 001 work; GLM does not define scope. Repos: github.com/tool72826/Docs (public audit surface) + github.com/tool72826/Stonk (private — this repo; GitHub displays the contract name STONK as "Stonk").

## Blockers
1. ~~Repo creation (403 on create_repository — integration lacks repo-creation scope)~~ RESOLVED 2026-12-03: user created both repos manually; staged bundle pushed as initial content (commits below).
2. Web research budget (15 calls/session) exhausted: literature verification + primary-source fetches (NEPSE notice, SEBON directive text, Finance Act 2083/Gazette/IRD, CDSC bylaws, NepseUnofficialApi / NepseAPI-Unofficial, NepseAlpha export, NRB endpoints) queued for next session.
3. R1.1–R1.6 spec lost in session context handoff (BLOCKED, recorded 2026-12-03 ~10:05 UTC, GitHub time): the Architect's Gate 000 revision list reached GLM only in a truncated chat message; not found in either repo (Docs last commit d6 06:24 UTC; Stonk last commit s2), local staging, upload/, or Drive. Verbatim re-paste requested from USER; no fixes fabricated (ADR-0008 #3).
4. Google Drive plugin lacks scopes (403 ACCESS_TOKEN_SCOPE_INSUFFICIENT): USER must disconnect/reconnect the plugin with all permissions granted — required for the ADR-0008 #4 DVC remote. No Drive operations until then.

## Commits (Gate 000 delivery, 2026-12-03, branch `main` both repos)
| ID | Repo | Commit SHA | Content |
| --- | --- | --- | --- |
| d1 | Docs | `7e865b0a5e24f75a116759c222d06464ae11653488792614a9497b7f8bf85654` | README.md (repo init; published status) |
| d2 | Docs | `8d01243a85545b427f064d8aa0b839390b59f05865bf6ac208029c4958bdee40` | source_register.csv + RESEARCH_LOCK.md |
| d3 | Docs | `ae9ff1886027fd7d0091a8bd48429d26b456ebdc3731914bf278553d8acfbbf1` | research/{verified_facts, conflicts, cost_tax_model, regulatory_timeline, data_source_inventory}.md |
| d4 | Docs | `5aabe57f8c7bba8dbfb7d8ebf9bc7250fde7030f2456c389cb75ca2f72b7539f` | research/literature/×2 + architecture/ + safety/ + decisions/ |
| s1 | Stonk | `09345543c2b98f5c2f8e0c0449fb0893e0e97fbd513ca1f2ed234b90200c0e69` | README.md + .gitignore (repo init) |
| d5 | Docs | `42adba2937a43dc9d1fccd4b198219058aa784227ccdffbf0de0b3963647a6c3` | review/gate-000/review_pack.md + PROJECT_STATE.md + review/gate-000/MANIFEST.md |
| s2 | Stonk | `0bafaa32772291d08d684cd3fded8caa10dfa8981fef65035e65fd48ebcc5dbc` | PROJECT_MEMORY.md mirror |
| d6 | Docs | `35c64d5054647d962f6aa08121e5099fe4f739c61f60ba3d47f2e1b97fb8162a` | MANIFEST.md typo fix (cost_tax_model hash char 2) |
| d7 | Docs | `1906c424808ca39119f618afc361a3daf37af149bcf5ab0f5587f0b54eaa95fa` | PROJECT_STATE.md (R1 intake, BLOCKED) + decisions/decisions.md (ADR-0008) |
| s3 | Stonk | `0af53039a189c78946d760d1078de1ed4de7d1b149aff93a6ef8b785fc4f1e13` | PROJECT_MEMORY.md mirror update |
| d8 | Docs | `1af6bfab817bc220a8db946b7085426d8291613bae31e131766d8a878257d71c` | timestamp corrections (GitHub server time) + d7/s3 SHAs logged |
| s4 | Stonk | (this commit) | PROJECT_MEMORY.md mirror update (timestamps + SHAs) |

d5/d6/s2/d7 SHAs fetched via `list_commits` (session start, ~10:04 UTC GitHub time); s3 SHA fetched from its push result; d8 SHA fetched via `list_commits` (this session, 10:30 UTC); only the s4 SHA (this commit) cannot appear here — recorded in the session report to USER; Docs/PROJECT_STATE.md §Commits is authoritative.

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
1. USER: re-paste the Architect's R1.1–R1.6 fix list verbatim (lost in context handoff).
2. USER: reconnect the Google Drive plugin with all permissions granted (ADR-0008 #4).
3. GLM: execute R1.1–R1.6 exactly as specified; push deltas to Docs after each task completion (ADR-0008 #1); back to WAITING_ARCHITECT_REVIEW. No Gate 001.
4. GLM (standing queue): verification queries (literature + primary sources); commit deltas to Docs.
5. Gate 001 only on APPROVED: skeleton + CI, reachability tests only, branch gate/001-skeleton; scope as fixed by the Architect.

## Do-not-build (see Docs/RESEARCH_LOCK.md)
No src/ code; no order automation; no data pipelines pre-Gate-002-audit; no RL; no corporate-action adjustment logic (formula UNKNOWN); no hard-coded commission/CGT values (effective-dated configs only).
