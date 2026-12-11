# ROAM — Roadmap

Milestones in rough order. Tick items as they land and record them in `CHANGELOG.md`.
Each milestone starts with a spec in `docs/specs/` and a plan in `docs/plans/`.

## M0 — Project scaffold
- [x] Git repository with private GitHub remote
- [x] pyproject.toml, ruff, format hook, project permissions
- [x] CLAUDE.md, subagents (reviewer, test-runner)
- [x] Vision draft, roadmap, ADRs, changelog, spec and plan templates

## M1 — Data I/O
- [ ] Load hourly spot price and wind generation curves from CSV
- [ ] Write hourly results and summary to CSV / Excel

## M2 — Composable asset blocks
- [ ] Restructure the model so assets (wind, PPA, market) are separate, reusable blocks

## M3 — Storage
- [ ] BESS with state-of-charge, efficiency and power/energy limits

## M4 — Conversion
- [ ] Power-to-X (e.g. electrolyser) with conversion efficiency and product offtake

## M5 — Scenarios and reporting
- [ ] Run and compare multiple scenarios (prices, capacities, tariffs)
- [ ] Reporting suited to investment cases

## Tooling backlog
- [ ] VISION interview: fill in the TODO sections of `docs/VISION.md` (do first)
- [ ] CI: GitHub Actions running `pytest` and `ruff` on every push and PR
- [ ] Branch + PR per feature once CI exists (see ADR 0002)
