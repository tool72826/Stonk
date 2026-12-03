# STONK — NEPSE Quantitative Research Engine (PRIVATE)

Private backend engine for the STONK project (NEPSE research/decision-support). **Companion public repo:** `Docs` (research, audit, gate review packs).

## Status
- **Gate 000 (Research Lock): research complete (PASS_WITH_CONDITIONS), awaiting Architect review. No engine code exists yet.** See PROJECT_MEMORY.md and the public Docs repo.

## Ground rules (contract-enforced)
- No engine code before Gate 001 approval. Work happens on `gate/NNN-*` branches; CI must be green; no merge to main before Architect approval.
- No automated or AI-placed orders — decision support with human-approved tickets only (regulatory constraint: SEBON directive, Aug 2026; no official TMS API).
- No secrets, tokens, credentials, personal accounts or holdings. `data/` is gitignored; raw market data stays out of git.
- Planned layout (Gate 001): `src/stonk/{common,calendar,data,reference,costs,backtest,research,risk,execution,rl}`, `scripts/`, `tests/`, `configs/` (effective-dated `market_rules.yaml`, `costs.yaml`, `sources.yaml`), pinned deps, GitHub Actions CI.
