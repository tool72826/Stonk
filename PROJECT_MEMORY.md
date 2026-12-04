# PROJECT_MEMORY — STONK (private mirror of Docs/PROJECT_STATE.md)

Last updated: 2026-12-04T02:00:00Z / 07:45 NPT (GitHub server time; the s5 commit timestamp is the cross-check anchor)

## Current gate
GATE 000 (Research Lock): research complete, verdict PASS_WITH_CONDITIONS; **published to both repos 2026-12-03 (05:12–06:24 UTC / 10:57–12:09 NPT)**. Architect revision rounds: **R1** (relayed by USER 2026-12-03; fix list R1.1–R1.6 lost in context handoff — superseded by later rounds), **R2** (relayed 2026-12-03; **R2.1 DONE & verified**: register rebuilt as part 1 (`source_register.csv`, 60 rows) + part 2 (`source_register_part2.csv`, +76 rows; 136 rows total), final state byte-identical to generator `append_register_v2.py`, final commit 35908c5f 2026-12-04T00:22:31Z; **R2.2–R2.4 NOT executed** — text lost mid-session, re-issued under R3.3/R3.4), **R3** (verdict **REVISION_REQUIRED** relayed by USER 2026-12-04 after 35908c5f: strict sequence Step 0 → R3.1 → R3.2 → R3.3 → R3.4 → R3.5 → R3.6 (record only), push after each item, end state WAITING_ARCHITECT_REVIEW; Gate 000 stays open; no Gate 001; **Step 0 = commit the R3 verdict VERBATIM as `specs/architect_specs/GATE-000-R3.md` and execute from that file only, never chat context**). **R3 verdict text was lost in the R3-intake session's context exhaustion BEFORE the Step-0 commit (third occurrence: R1 full, R2 partial — R2.2–R2.4, R3 pre-Step-0) — BLOCKED / WAITING_R3_SPEC: verbatim re-paste requested from USER (evidence + preserved fragments: Docs/PROJECT_STATE.md Blockers #5 and §R3 fragments).** R3 acknowledgments: R2.1 verified; C-02 accepted (0.36/0.33/0.31/0.27/0.24 since 2024-05-14; pre-2081 0.40/0.37/0.34/0.30/0.27); AS-0001 permanently withdrawn; C-03/C-07 SECONDARY_VERIFIED; R1.6 SATISFIED; RL-on-NEPSE L01 accepted. Per Workflow Amendment v2.1 (Docs decisions/decisions.md ADR-0008): no engine code before APPROVED relayed by USER; no Gate 001 work; GLM does not define scope. Repos: github.com/tool72826/Docs (public audit surface) + github.com/tool72826/Stonk (private — this repo; GitHub displays the contract name STONK as "Stonk").

## Blockers
1. ~~Repo creation (403 on create_repository — integration lacks repo-creation scope)~~ RESOLVED 2026-12-03: user created both repos manually; staged bundle pushed as initial content.
2. ~~Web research budget (15 calls/session) exhausted~~ RESOLVED 2026-12-03 (verification session, 11 web calls).
3. ~~R1.1–R1.6 spec lost in context handoff~~ SUPERSEDED by rounds R2/R3 (un-delivered R2.2–R2.4 re-issued under R3.3/R3.4).
4. Google Drive plugin lacks scopes (403 ACCESS_TOKEN_SCOPE_INSUFFICIENT; re-probed 2026-12-04 ~01:54 UTC: still denied): USER must disconnect/reconnect the plugin with all permissions granted — required for the ADR-0008 #4 DVC remote. No Drive operations until then.
5. R3 verdict (Step 0 + R3.1–R3.6) lost in the R3-intake session's context exhaustion BEFORE the Step-0 spec-file commit (BLOCKED, recorded 2026-12-04 ~01:55 UTC, GitHub time): searched Docs (HEAD 35908c5f, no later commit; `specs/architect_specs/GATE-000-R3.md` / `specs/spec.md` / `decisions/ADR-0008.md` all HTTP 404; no issues; no PRs), Stonk (HEAD s4 a2ff07be 2026-12-03T10:35:27Z), local sandbox (ripgrep sweeps → 0 matching files), Gmail (0 messages), Drive (inaccessible). Verbatim re-paste requested; no R3 items executed (ADR-0008 #3).

## Commits (Gate 000 delivery, 2026-12-03→04, branch `main` both repos)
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
| d9 | Docs | `6a08c71372d71730d69bd33609b9b9aca245fb2a96a8bda2bc689f56be6e2e65` | research/conflicts.md + verified_facts.md (C-02/C-03/C-07 resolved) |
| d10 | Docs | `368f83c4ddbacbbb8f0c0898eab85efc777d6ddf9e13faf207b98b58fc775f89` | research/{cost_tax_model, regulatory_timeline, data_source_inventory}.md (verification pass) |
| d11 | Docs | `d50bf00320d9c026ae70ee6b560fcd5348062fc51b8c6689735f0536ae0f5662` | research/literature/×2 rewritten (citations verified; RL-on-NEPSE answered) |
| s4 | Stonk | `a2ff07be612dba7a3b5cbb9ab0093c3e3c9fb5d1072d88c441c3996260f485a0` | PROJECT_MEMORY.md mirror update (timestamps + SHAs) |
| d12 | Docs | `45763be94c7e662acc8f12bc5a58c407f3f309794a611d585691942796f4168e` | PROJECT_STATE.md (verification-session log; commit table completion) |
| d13 | Docs | `03ecc677d792b205bd1a9fea9ccc6eaf5edd9e755da2af22b1fe0b16e5899ca2` | source_register.csv part 1 of 2 (header + A01–B23, byte-identical repush) |
| d14 | Docs | `e09e5f5281ca1ddc67ce9c5803350c8ef6c0493387b6f1e524e24cf0b5e46988` | source_register.csv + part-2 link comment block (rows unchanged) |
| d15 | Docs | `a88e37e55c67f9edf6f8b08ed2e9cd2b98f99150b9a2ff25e3b5b73473d53b54` | source_register.csv fix 3 transcription slips (A11/A19/B02) |
| d16 | Docs | `6c65882fbb5d67bbfc97d681d83d10428f71ee9bfe56dd92a463593e0810bb36` | source_register_part2.csv +76 rows (A38–A57, B24–B32, D01–D13, L01–L34) |
| d17 | Docs | `015c8c77e7f2625e333f59b03759ea9bb3ba566005d89867d2da886bfb4df83b` | part2 fix B32 double-space (read-back vs generator) |
| d18 | Docs | `86c44f673e85992c1fc3a0a00278dd9e236b305d8ca0e3a01edbf33b8453d568` | part2 fix L33 CSV-quoting |
| d19 | Docs | `178f8bd934ff5b1f9027580b35d8c510fa69ac5f70e924c937fedc2fc088973e` | part2 fixes B29/L07/L12/L14 |
| d20 | Docs | `ee47db53c7207537d9cdb2ef32202b857d49780bfbd8f6872ed6325fec62817f` | part2 fix L15 URL |
| d21 | Docs | `d3f79d229d915a9495e9fb730885a8e761d4edcdbe5d3644d98067189fd83bed` | part2 fix D07 claim field |
| d22 | Docs | `35908c5fffe66b94a5b93ae0fc64aeea9e412f39d3af6ff7bb3ceba239b06edb` | part2 fix A49 year; register complete: 136 rows byte-identical to generator |
| d23 | Docs | `7f8bd54b076f1e044edaf32e1a87cb4241b99cf52a802cfaae2d1d78763c0d24` | PROJECT_STATE.md (R3 intake: WAITING_R3_SPEC; fragments preserved; commit table completed) — 2026-12-04T02:28:22Z, read-back verified sha256 65ac8165… |
| s5 | Stonk | (this commit) | PROJECT_MEMORY.md mirror catch-up (R2 round + R3 intake state) |

## Key resolved facts (details in Docs)
- Mon–Fri week from 2026-04-06 (was Sun–Thu); sessions 10:30–11:00 pre-open / 11:00–15:00 continuous.
- Band ±15% and circuit breakers (5% first-2h → 15-min halt; 8% → day close) from 2026-04-20 (band was ±10%).
- T+2 stands. Intraday/short/SLB/margin not live (draft regs 2083 out 2026-11-05).
- CGT (resident individuals, listed): 5/7.5 (≤2026-07-16) → 7.5/10 (07-17..09-21) → 5/3.75 (≥09-22); final tax; WACC basis; oldest lots first.
- Commission: C-02 RESOLVED (accepted in R3) — 0.36/0.33/0.31/0.27/0.24 (min Rs 10) since 2024-05-14; pre-2081 0.40/0.37/0.34/0.30/0.27. Commission split 79.4/20/0.6; SEBON fee 0.015% both sides; DP Rs 25/scrip/transfer day. AS-0001 permanently withdrawn (R3).
- Aug 2026 SEBON directive suspends AI-based order entry; no official TMS API → decision support + human tickets only (hard constraint).

## Scope (fixed by contract, ratified by findings)
Long-only + cash; T+2; human tickets only; backtester = single source of truth; effective-dated configs for all regime-dependent values; contextual bandit → offline constrained RL (Gate 006+); LLM = features only.

## Next steps
1. USER: re-paste the Architect's R3 verdict VERBATIM (Step 0 + R3.1–R3.6; lost before the Step-0 commit — Blockers #5).
2. USER: reconnect the Google Drive plugin with all permissions granted (ADR-0008 #4; still 403 as of 2026-12-04 ~01:54 UTC).
3. GLM: on receipt — Step 0 (commit verdict verbatim as specs/architect_specs/GATE-000-R3.md), then R3.1→R3.6 strictly in order from that file; push deltas after each item (ADR-0008 #1); back to WAITING_ARCHITECT_REVIEW. No Gate 001.
4. GLM (Gate 002 fetch queue, on gate opening): IRD FY 2083/84 PDF; Nepal Gazette CGT text (C-01); SEBON commission directive (C-02 primary); CDSC bylaw (C-07 primary); NEPSE notices (week/band/CB); SEBON AI-order directive.
5. Gate 001 only on APPROVED: skeleton + CI, reachability tests only, branch gate/001-skeleton; scope as fixed by the Architect.

## Do-not-build (see Docs/RESEARCH_LOCK.md)
No src/ code; no order automation; no data pipelines pre-Gate-002-audit; no RL; no corporate-action adjustment logic (formula UNKNOWN); no hard-coded commission/CGT values (effective-dated configs only).

SHAs fetched via `list_commits` / push results (latest fetch 2026-12-04 ~02:3x UTC; d23 read-back verified via raw fetch + sha256); the s5 SHA is recorded in the session report to USER; Docs/PROJECT_STATE.md §Commits is authoritative.
