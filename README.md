# ROAM

**ROAM** (Revenue Optimisation and Asset Modelling) is a linear programming model built with [Pyomo](https://www.pyomo.org/) and solved with [HiGHS](https://highs.dev/).

The first version optimises how a wind farm meets a fixed-volume PPA hour by hour. In each hour the model chooses how much wind goes to the PPA, how much shortfall is bought on the spot market, how much surplus is exported and how much is curtailed. The goal is to maximise net revenue.

Later versions will add energy storage and energy conversion. See [docs/VISION.md](docs/VISION.md) and [docs/ROADMAP.md](docs/ROADMAP.md).

## Quick start

From this folder, in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

python -m roam      # solve a four-hour demo case
pytest              # run the tests
ruff check .        # lint
```

The demo prints net revenue (13,575.00 EUR) and the hourly dispatch.

## Project layout

```
ROAM/
├── roam/
│   ├── __init__.py     # public API: RoamInputs, build_model, solve
│   ├── __main__.py     # demo run (python -m roam)
│   └── model.py        # the Pyomo model
├── tests/
│   └── test_model.py   # small cases whose optimum can be checked by hand
├── docs/              # vision, roadmap, ADRs, specs, plans
├── .claude/           # Claude Code settings, hook, subagents
├── CLAUDE.md          # briefing for Claude Code
├── CHANGELOG.md
├── pyproject.toml     # project metadata, pytest and ruff config
├── requirements.txt
└── README.md
```

## The model

**Sets.** `T` is the set of hours 0 … N-1.

**Parameters** (fields of `RoamInputs`)

| Name | Default | Unit | Meaning |
|---|---|---|---|
| `spot_price[t]` | (required) | EUR/MWh | Hourly spot price |
| `wind_generation[t]` | (required) | MW | Available wind in each hour |
| `ppa_capacity_mw` | 100 | MW | Volume that must be delivered every hour |
| `ppa_price` | 70 | EUR/MWh | Price received for PPA delivery |
| `import_tariff` | 10 | EUR/MWh | Added to the cost of spot purchases |
| `export_tariff` | 1.5 | EUR/MWh | Deducted from spot export revenue |

**Decision variables** (all ≥ 0, MW): `wind_to_ppa[t]`, `spot_buy[t]`, `spot_export[t]`, `curtail[t]`

**Constraints**

- Wind balance: `wind_to_ppa + spot_export + curtail = wind_generation`
- PPA balance: `wind_to_ppa + spot_buy = ppa_capacity_mw`

**Objective** (maximise)

```
Σ_t  ppa_price · ppa_capacity
   − (spot_price + import_tariff) · spot_buy
   + (spot_price − export_tariff) · spot_export
```

Because the problem is linear, the solver returns a globally optimal solution.

## Using it from Python

```python
from roam import RoamInputs, solve

inputs = RoamInputs(
    spot_price=[45.0, 80.0, -5.0],
    wind_generation=[150.0, 60.0, 200.0],
    ppa_capacity_mw=100,
)
result = solve(inputs)  # uses HiGHS (appsi_highs) by default
print(result["net_revenue"])
print(result["hourly"][0])  # one dict per hour
```

To inspect the model without solving it, call `build_model(inputs)` and then `model.pprint()`.

### Changing the solver

`solve(inputs, solver_name="glpk")` works with any LP solver that Pyomo can find, such as `glpk`, `cbc` or `gurobi`. HiGHS installs with pip through `highspy`. The other solvers must be installed separately and be on your `PATH`.

## Tests

`pytest` runs `tests/test_model.py`. Each test uses one or a few hours, so you can check the expected optimum by hand. When you add a constraint or change the objective, add a small test of the same kind.

## Development

ROAM is developed with Claude Code. [CLAUDE.md](CLAUDE.md) holds the commands, conventions and working loop:

1. Pick an item from [docs/ROADMAP.md](docs/ROADMAP.md).
2. Write a spec in `docs/specs/` and a plan in `docs/plans/`.
3. Implement; `pytest` and `ruff check .` must pass.
4. Update [CHANGELOG.md](CHANGELOG.md) and tick the roadmap item.

Design decisions are recorded in [docs/adr/](docs/adr/).

For M1 (data I/O), the DK1 price and yield curves in `Python projects/Pyomo Project/Input` are a candidate data source.
