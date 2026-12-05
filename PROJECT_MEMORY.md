# PROJECT_MEMORY — STONK (private mirror of Docs/PROJECT_STATE.md)

Last updated: 2026-12-05 (R3.4a session; GitHub server time; the s6 commit timestamp is the cross-check anchor)

## Current gate
GATE 000 (Research Lock): research complete, verdict PASS_WITH_CONDITIONS; published to both repos 2026-12-03 (05:12–06:24 UTC / 10:57–12:09 NPT). Architect revision rounds: **R1** (relayed 2026-12-03; fix list R1.1–R1.6 lost in context handoff — superseded by later rounds), **R2** (relayed 2026-12-03; R2.1 DONE & verified at 35908c5f; R2.2–R2.4 text lost mid-session — re-issued under R3.3/R3.4), **R3** (verdict **REVISION_REQUIRED** relayed 2026-12-04 after 35908c5f 00:22:31Z) — **ROUND R3 IN PROGRESS**. Gate 000 stays OPEN; no Gate 001; no engine code. End state after all R3 checklist boxes are ticked: WAITING_ARCHITECT_REVIEW (no self-approval: Gate 000 closes only on the Architect's verdict relayed by the user).

**R3 protocol (durable spec)**: verdict committed VERBATIM as specs/architect_specs/GATE-000-R3.md (Step 0, 669bba4, 2026-12-04T03:20:25Z); all execution reads that file only, never chat context; one item per session; push after each item; tick each completed item in the spec file and push; architect assessment blocks appended to that file verbatim and executed from there.

**R3 progress (verified at explicit SHAs, never main):**
- **Step 0 DONE** (669bba4).
- **R3.1 DONE** (a5590dc + correction 91b35d0 + tick 81a577a): ShareHub API suite registered as D14 (LOCATED; user_provided_inventory) + inventory section with mandatory caveats.
- **R3.2 DONE** (c464222 + L13-fix 22c7754 + tick 9ad82d6; architect inputs 9d0f5ea, b861401): viking303 D15 (Kaggle CC0 backfill) + D16 (GitHub daily) SOURCE_CONFIRMED + inventory section (schema A/B, dedup key, merolagani provenance). Architect CLOSED AND ACCEPTED at 9ad82d6 (register 60 + 79 = 139).
- **R3.3 DONE** (43ac3a5 re-tags + 8db516e verified_facts taxonomy + c8f88ae tick; architect input 6fe475c): 23 misused PRIMARY_CONFIRMED rows re-tagged SOURCE_CONFIRMED (status+notes only; D05/D06 kept PRIMARY_CONFIRMED — official NRB pages; part 1 untouched); 8-status taxonomy + parsed counts + ZERO-build-critical sentence. Architect ACCEPTED AND CLOSED at c8f88ae.
- **R3.4 SPLIT (architect, binding, 2026-12-05)**: R3.4a (PROJECT_STATE.md rewrite + Stonk mirror) / R3.4b (review/gate-000/verification_log.md + ADR-0009) / R3.4c (RESEARCH_LOCK.md update + inventory hygiene + LOCATED 9th-status taxonomy; existing R3.4 SCOPE ADDITION blocks bound to R3.4c). Split block appended verbatim (09213444) and applied to the checklist (765e659c).
- **R3.4a DONE (this session, 2026-12-05)**: PROJECT_STATE.md rewritten to the true current state (ff240a33 — stale BLOCKED/WAITING_R3_SPEC status and §R3 fragments removed; counts corrected; commit table completed through c8f88ae and this session); this mirror updated (s6) and verified via get_commit full patch.
- **NEXT UNCHECKED: R3.4b.** Remaining: R3.4b, R3.4c, R3.5a, R3.5b, R3.5c, R3.6 (record only).

R3 acknowledgments: R2.1 verified; C-02 accepted (0.36/0.33/0.31/0.27/0.24 since 2024-05-14; pre-2081 0.40/0.37/0.34/0.30/0.27); AS-0001 permanently withdrawn; C-03/C-07 SECONDARY_VERIFIED; R1.6 SATISFIED; RL-on-NEPSE L01 accepted.

## Blockers
1. ~~Repo creation (403 — no repo-creation scope)~~ RESOLVED 2026-12-03: repos created manually by USER; staged bundle pushed as initial content.
2. ~~Web research budget exhausted (15 calls)~~ RESOLVED 2026-12-03 (verification session, 11 web calls).
3. ~~R1.1–R1.6 spec lost in context handoff~~ RESOLVED by the durable-spec protocol: un-delivered R2.2–R2.4 re-issued under R3.3/R3.4; spec file committed before execution; never executed from chat context.
4. **Google Drive — RESOLVED FOR READ (2026-12-05, per architect)**: DriveAbout.Get and file listing succeed; quota 15 GB, ~238 KB used. **Write operations UNTESTED.** DVC remote configuration DEFERRED to Gate 002 per the do-not-build list — no Drive write attempts before then.
5. ~~R3 verdict lost pre-Step-0 (third spec-persistence occurrence: R1 full, R2 partial, R3 pre-Step-0)~~ RESOLVED 2026-12-04 by the durable-spec protocol: USER re-pasted the verdict; committed verbatim at Step 0 (669bba4); R3.1 onward executed strictly from the committed file.

## Commits (Gate 000, 2026-12-03 → 2026-12-05, branch `main` both repos; SHAs + timestamps are GitHub server values; Docs/PROJECT_STATE.md §Commits is authoritative)
| ID | Repo | Commit SHA | Content — timestamp (UTC) |
| --- | --- | --- | --- |
| d1 | Docs | `7e865b0a5e24f75a116759c222d06464ae11653488792614a9497b7f8bf85654` | README.md (repo init; published status) — 2026-12-03T05:12:16Z |
| d2 | Docs | `8d01243a85545b427f064d8aa0b839390b59f05865bf6ac208029c4958bdee40` | source_register.csv + RESEARCH_LOCK.md — 2026-12-03T05:15:29Z |
| d3 | Docs | `ae9ff1886027fd7d0091a8bd48429d26b456ebdc3731914bf278553d8acfbbf1` | research/{verified_facts, conflicts, cost_tax_model, regulatory_timeline, data_source_inventory}.md — 2026-12-03T05:24:50Z |
| d4 | Docs | `5aabe57f8c7bba8dbfb7d8ebf9bc7250fde7030f2456c389cb75ca2f72b7539f` | research/literature/×2 + architecture/ + safety/ + decisions/ — 2026-12-03T05:52:22Z |
| s1 | Stonk | `09345543c2b98f5c2f8e0c0449fb0893e0e97fbd513ca1f2ed234b90200c0e69` | README.md + .gitignore (repo init) — 2026-12-03T05:16:04Z |
| d5 | Docs | `42adba2937a43dc9d1fccd4b198219058aa784227ccdffbf0de0b3963647a6c3` | review/gate-000/review_pack.md + PROJECT_STATE.md + MANIFEST.md — 2026-12-03T06:10:45Z |
| s2 | Stonk | `0bafaa32772291d08d684cd3fded8caa10dfa8981fef65035e65fd48ebcc5dbc` | PROJECT_MEMORY.md (mirror) — 2026-12-03T06:12:43Z |
| d6 | Docs | `35c64d5054647d962f6aa08121e5099fe4f739c61f60ba3d47f2e1b97fb8162a` | MANIFEST.md typo fix — 2026-12-03T06:24:43Z |
| d7 | Docs | `1906c424808ca39119f618afc361a3daf37af149bcf5ab0f5587f0b54eaa95fa` | PROJECT_STATE.md (R1 intake, BLOCKED) + decisions/decisions.md (ADR-0008) — 2026-12-03T10:11:23Z |
| s3 | Stonk | `0af53039a189c78946d760d1078de1ed4de7d1b149aff93a6ef8b785fc4f1e13` | PROJECT_MEMORY.md mirror update — 2026-12-03T10:12:26Z |
| d8 | Docs | `1af6bfab817bc220a8db946b7085426d8291613bae31e131766d8a878257d71c` | PROJECT_STATE.md + decisions/decisions.md timestamp corrections — 2026-12-03T10:27:59Z |
| s4 | Stonk | `a2ff07be612dba7a3b5cbb9ab0093c3e3c9fb5d1072d88c441c3996260f485a0` | PROJECT_MEMORY.md mirror update (timestamps + SHAs) — 2026-12-03T10:35:27Z |
| d9 | Docs | `6a08c71372d71730d69bd33609b9b9aca245fb2a96a8bda2bc689f56be6e2e65` | research/conflicts.md + verified_facts.md (C-02/C-03/C-07 resolved) — 2026-12-03T11:18:23Z |
| d10 | Docs | `368f83c4ddbacbbb8f0c0898eab85efc777d6ddf9e13faf207b98b58fc775f89` | research/{cost_tax_model, regulatory_timeline, data_source_inventory}.md — 2026-12-03T15:04:36Z |
| d11 | Docs | `d50bf00320d9c026ae70ee6b560fcd5348062fc51b8c6689735f0536ae0f5662` | research/literature/×2 rewritten (citations VERIFIED; RL-on-NEPSE ANSWERED) — 2026-12-03T15:10:01Z |
| d12 | Docs | `45763be94c7e662acc8f12bc5a58c407f3f309794a611d585691942796f4168e` | PROJECT_STATE.md (verification-session log) — 2026-12-03T15:12:14Z |
| d13 | Docs | `03ecc677d792b205bd1a9fea9ccc6eaf5edd9e755da2af22b1fe0b16e5899ca2` | source_register.csv part 1 of 2 (byte-identical repush) — 2026-12-03T15:16:02Z |
| d14 | Docs | `e09e5f5281ca1ddc67ce9c5803350c8ef6c0493387b6f1e524e24cf0b5e46988` | source_register.csv + part-2 link comment block — 2026-12-03T15:54:35Z |
| d15 | Docs | `a88e37e55c67f9edf6f8b08ed2e9cd2b98f99150b9a2ff25e3b5b73473d53b54` | source_register.csv fix 3 transcription slips (A11/A19/B02) — 2026-12-03T16:04:39Z |
| d16 | Docs | `6c65882fbb5d67bbfc97d681d83d10428f71ee9bfe56dd92a463593e0810bb36` | source_register_part2.csv +76 rows — 2026-12-03T16:16:41Z |
| d17 | Docs | `015c8c77e7f2625e333f59b03759ea9bb3ba566005d89867d2da886bfb4df83b` | part2 fix B32 double-space — 2026-12-03T16:37:47Z |
| d18 | Docs | `86c44f673e85992c1fc3a0a00278dd9e236b305d8ca0e3a01edbf33b8453d568` | part2 fix L33 CSV-quoting — 2026-12-03T17:13:52Z |
| d19 | Docs | `178f8bd934ff5b1f9027580b35d8c510fa69ac5f70e924c937fedc2fc088973e` | part2 fixes B29/L07/L12/L14 — 2026-12-03T17:20:53Z |
| d20 | Docs | `ee47db53c7207537d9cdb2ef32202b857d49780bfbd8f6872ed6325fec62817f` | part2 fix L15 URL — 2026-12-03T17:26:36Z |
| d21 | Docs | `d3f79d229d915a9495e9fb730885a8e761d4edcdbe5d3644d98067189fd83bed` | part2 fix D07 claim field — 2026-12-03T17:30:43Z |
| d22 | Docs | `35908c5fffe66b94a5b93ae0fc64aeea9e412f39d3af6ff7bb3ceba239b06edb` | part2 fix A49 year; register 136 rows byte-identical to generator — 2026-12-04T00:22:31Z |
| d23 | Docs | `7f8bd54b076f1e044edaf32e1a87cb4241b99cf52a802cfaae2d1d78763c0d24` | PROJECT_STATE.md (R3 intake: WAITING_R3_SPEC; R3 fragments preserved) — 2026-12-04T02:28:22Z |
| s5 | Stonk | `850a070f366c12d12f513f80a82f8d8aaa66b197b2b2ee5a4d13bc6b10c82f08` | PROJECT_MEMORY.md mirror catch-up (R2 round + R3 intake state) — 2026-12-04T02:40:41Z |
| d24 | Docs | `669bba410de852cbc475dbd0c553f6217a5a094b3e2e64c28dcb026504e43aca` | Step 0 — GATE-000-R3.md architect spec committed VERBATIM (durable spec) — 2026-12-04T03:20:25Z |
| d25 | Docs | `a5590dc08ef41f082efeb0a321320fcbf9cd87d12ba7c3175a87db7e19cde034` | R3.1 — ShareHub registered as D14 (part2 CSV + inventory section) — 2026-12-04T05:56:17Z |
| d26 | Docs | `91b35d086d2af411ccd861291ccbd0de4cdbcb481395d7923f66c425da551d30` | R3.1 corrected — part2 fix 2 transcription slips (A39, L14) — 2026-12-04T06:10:11Z |
| d27 | Docs | `81a577abd0bdb062c330f4f6d3601d3cdd2cd819204857620b8c8536c1f88f65` | R3.1 done — tick R3.1 — 2026-12-04T06:14:35Z |
| d28 | Docs | `9d0f5ea885b7bc337871d88de9698dd531a19b0ad4b2b7201108f1e882bb3734` | GATE-000-R3 — architect R3.2 clarification + R3.4 scope addition — 2026-12-04T09:00:22Z |
| d29 | Docs | `c464222d8ada489afd11da6734ce5ee9efb23e2bd6e7ce6e231e23e1a961476f` | R3.2 — viking303 D15 + D16 SOURCE_CONFIRMED + inventory section — 2026-12-04T09:37:16Z |
| d30 | Docs | `b861401e5d5b7fdd15abaf525e1baecf841b36ff265a4782e1905dacd5e15efe` | GATE-000-R3 — architect assessment of R3.2 + R3.2-FIX + ratified findings + verification rule — 2026-12-04T12:01:53Z |
| d31 | Docs | `22c7754336bd5b0ba0553209276e69348aced19b03a7b2525d4596ec29ce620a` | R3.2-FIX — L13 exact_quote restored to 81a577a baseline — 2026-12-04T13:07:31Z |
| d32 | Docs | `9ad82d6f9eca215d4cbbfb008ea9e1d7254f62d6d46252ac6e139f4eff9c6001` | R3.2 done — tick R3.2 (full-row diff verified) — 2026-12-04T16:45:57Z |
| d33 | Docs | `6fe475cc2c8bdd374ec9bd6750008b4950f5772cbb3ecdc4991b5c11348853f6` | GATE-000-R3 — architect R3.2 closure + R3.3 clarification + verification rule refinement — 2026-12-04T17:06:16Z |
| d34 | Docs | `43ac3a5a4a24226da93176d66ebd7b99627796011b4e7c2c3b16642494bf4193` | R3.3 — 23 re-tags (status+notes only; D05/D06 kept; part 1 untouched) — 2026-12-04T17:24:01Z |
| d35 | Docs | `8db516eb71f9d72b5762aa6dc77085a98079bced0be6e6b51a5e51199de196da` | R3.3 — verified_facts.md taxonomy + parsed counts (139 = 60+79) + ZERO sentence — 2026-12-04T17:30:12Z |
| d36 | Docs | `c8f88ae82a413d0f6760334b0659536ab7c362b6699a25736e33fefd9d6581b7` | R3.3 done — tick R3.3 (one character) — 2026-12-05T01:21:57Z |
| d37 | Docs | `09213444cbdc1fc70ddfeea63b27b1b19166f9f4532c5d48b12cf850b1cd1380` | GATE-000-R3 — append architect assessment of R3.3 closure verbatim — 2026-12-05T01:43:35Z |
| d38 | Docs | `765e659c9ae278012e9881c4ff783749f87b8d4922810facaa5ae5e551415c5e` | GATE-000-R3 — apply R3.4 split (checklist R3.4a/R3.4b/R3.4c) — 2026-12-05T01:46:10Z |
| d39 | Docs | `ff240a33ff8258e214cbb02053ac90ad264acfa129d464fbbfb1e71f6206d7f2` | PROJECT_STATE.md rewrite (R3.4a) — 2026-12-05T02:27:18Z |
| s6 | Stonk | (this commit) | PROJECT_MEMORY.md mirror catch-up (R3.4a state) |
| d40 | Docs | (follows s6) | GATE-000-R3 — tick [x] R3.4a |

## Key resolved facts (details in Docs)
- Mon–Fri week from 2026-04-06 (was Sun–Thu); sessions 10:30–11:00 pre-open / 11:00–15:00 continuous.
- Band ±15% and circuit breakers (5% first-2h → 15-min halt; 8% → day close) from 2026-04-20 (band was ±10%).
- T+2 stands. Intraday/short/SLB/margin not live (draft regs 2083 out 2026-11-05).
- CGT (resident individuals, listed): 5/7.5 (≤2026-07-16) → 7.5/10 (07-17..09-21) → 5/3.75 (≥09-22); final tax; WACC basis; oldest lots first. R3.5b settles the residual 10%/7.5% claims and the gazette date.
- Commission C-02 RESOLVED (accepted in R3): 0.36/0.33/0.31/0.27/0.24 (min Rs 10) since 2024-05-14; pre-2081 0.40/0.37/0.34/0.30/0.27. Commission split 79.4/20/0.6; SEBON fee 0.015% both sides; DP Rs 25/scrip/transfer day. AS-0001 permanently withdrawn (R3).
- Register (recomputed 2026-12-05 at 43ac3a5/c8f88ae): 139 data rows = 60 (part 1: A01–B23) + 79 (part 2: A38–A57, B24–B32, D01–D16, L01–L34); PRIMARY_CONFIRMED 2 (D05/D06), SOURCE_CONFIRMED 25, SECONDARY_VERIFIED 34, SECONDARY 65, PRIMARY_PENDING 4, CONFLICTED 5, UNKNOWN 3, LOCATED 1 (D14 ShareHub), ASSUMPTION 0. ZERO build-critical regulatory facts are PRIMARY_CONFIRMED (week/band/CB/CGT/commission/close-out all SECONDARY_VERIFIED pending official texts — R3.5a/R3.5b).
- Aug 2026 SEBON directive suspends AI-based order entry; no official TMS API → decision support + human tickets only (hard constraint).
- Data spine: ShareHub D14 (LOCATED) primary daily SPINE; viking303 D15 (Kaggle CC0) historical floorsheet backfill + D16 (GitHub) ongoing daily — same upstream (merolagani), NOT independent corroboration of each other; D16 license NOT cleared (vs D15 CC0).

## Scope (fixed by contract, ratified by findings)
Long-only + cash; T+2; human tickets only; backtester = single source of truth; effective-dated configs for all regime-dependent values; contextual bandit → offline constrained RL (Gate 006+); LLM = features only.

## Next steps
1. GLM (next session, one item per session): R3.4b — create review/gate-000/verification_log.md (read-back method, slips found and fixed across d13–d22, raw-URL verification procedure) + add ADR-0009 to decisions/decisions.md (recording R2/R3, the durable-spec session protocol, and the ENGLISH-ONLY rule).
2. Then in order: R3.4c (RESEARCH_LOCK.md update + inventory hygiene: intro citing BOTH register CSVs, "Last updated" line refresh, "Known data risks" date header refresh, LOCATED formalised as the 9th status — D14 stays LOCATED, do not re-tag); R3.5a official texts; R3.5b CGT primary; R3.5c corporate-action adjustment formula; R3.6 record-only; then set WAITING_ARCHITECT_REVIEW and mirror.
3. GLM (Gate 002 fetch queue, on gate opening): IRD FY 2083/84 PDF (B25); Nepal Gazette CGT text; SEBON commission directive (C-02 primary); CDSC bylaw (C-07 primary); NEPSE notices (week/band/CB); SEBON AI-order directive.
4. USER: no pending re-paste. Drive read OK (15 GB quota, ~238 KB used; write untested — DVC remote deferred to Gate 002 per do-not-build).
5. Gate 001 only on APPROVED: skeleton + CI, reachability tests only, branch gate/001-skeleton; scope as fixed by the Architect.

## Do-not-build (see Docs/RESEARCH_LOCK.md)
No src/ code; no order automation; no data pipelines pre-Gate-002-audit; no RL; no corporate-action adjustment logic (formula UNKNOWN); no hard-coded commission/CGT values (effective-dated configs only).

SHAs fetched via `list_commits`/`get_commit`/verified push responses (latest fetch 2026-12-05, R3.4a session; d37/d38/d39 read-back verified at their explicit SHAs); the s6/d40 SHAs are recorded in the session report to USER; Docs/PROJECT_STATE.md §Commits is authoritative.
