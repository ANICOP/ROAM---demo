# ADR 0001: Pyomo + HiGHS, linear programming only

Status: accepted · Date: 2026-12-11

## Context
ROAM optimises hourly dispatch and revenue for renewable assets. Results will support
investment cases, so they must be correct, reproducible and explainable. The team works in
Python and has no commercial solver licence by default.

## Options considered
- **Pyomo + HiGHS** — open source, Python-native, solver-agnostic (can switch to Gurobi/CPLEX
  later), HiGHS installs with pip (`highspy`) and is fast for LP/MIP.
- **PuLP** — simpler, but less flexible for block-structured models and fewer solver options.
- **Commercial modelling language (e.g. GAMS, AMPL)** — powerful, but adds licences and a
  second language.

## Decision
Use Pyomo with HiGHS (`appsi_highs`) as the default solver. Keep the model a pure LP: continuous
variables only, linear constraints and objective.

## Consequences
- Solutions are globally optimal and fast, and small cases can be checked by hand.
- Some behaviour cannot be expressed as an LP (e.g. minimum run levels, no simultaneous
  charge/discharge in storage, start-up costs). When a feature needs integer variables, write a
  new ADR that weighs accuracy against solve time and explainability.
- Any LP solver Pyomo supports can be swapped in through `solve(..., solver_name=...)`.
