# ROAM

Revenue Optimisation and Asset Modelling: an hourly Pyomo LP for renewable assets, solved with
HiGHS. Why it exists and where it is going: `docs/VISION.md`.

# Commands (PowerShell, from the repo root)
- Activate venv: `.\.venv\Scripts\Activate.ps1`
- Install: `pip install -r requirements.txt`
- All tests: `pytest`
- One test: `pytest tests/test_model.py::<test_name>`
- Lint: `ruff check .`
- Format: `ruff format .`
- Demo: `python -m roam` (expected net revenue: 13,575.00 EUR)

# Conventions
- LP only: no integer or binary variables unless an ADR changes that (see ADR 0001).
- Put units in names or comments: MW, MWh, EUR/MWh.
- Every new constraint or objective term gets a small test whose optimum can be checked by hand.
- Validate inputs in the input dataclasses (`__post_init__`), not inside the model.
- Results will feed investment cases: correctness and traceability beat speed.

# Gotchas
- The default solver is `appsi_highs`, which needs the pip package `highspy`. Other solvers
  (glpk, cbc, gurobi) need a separate install and must be on PATH.
- A PostToolUse hook runs `ruff format` on edited `.py` files. It needs the project `.venv`;
  without it the hook silently does nothing.

# Working loop
1. Pick an item from `docs/ROADMAP.md`.
2. Write a spec in `docs/specs/<feature>.md`.
3. Plan in plan mode; save it as `docs/plans/<feature>.md`.
4. Implement.
5. `pytest` and `ruff check .` pass.
6. Run the `reviewer` subagent against the spec.
7. Update `CHANGELOG.md` and tick the item in `docs/ROADMAP.md`.
8. Make a small conventional commit (`feat:`, `fix:`, `docs:`, `chore:`).

# Context (read when relevant)
- Vision, users, non-goals: `docs/VISION.md`
- Milestones and backlog: `docs/ROADMAP.md`
- Decisions and rationale: `docs/adr/`
- Feature specs: `docs/specs/`
- Active plans: `docs/plans/` (finished ones move to `docs/plans/archive/`)
- Change history: `CHANGELOG.md`
