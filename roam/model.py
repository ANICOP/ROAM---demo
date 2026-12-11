"""ROAM core model: an hourly linear dispatch problem built with Pyomo.

A wind farm must deliver a fixed PPA volume every hour. Each hour the model decides
how much wind goes to the PPA, how much shortfall is bought on the spot market,
how much surplus wind is exported, and how much is curtailed. The objective is to
maximise net revenue. Every constraint and the objective are linear, so any LP
solver (HiGHS by default) solves it to global optimality.
"""

from __future__ import annotations

from dataclasses import dataclass

from pyomo.environ import (
    ConcreteModel,
    Constraint,
    NonNegativeReals,
    Objective,
    RangeSet,
    SolverFactory,
    Var,
    maximize,
    value,
)
from pyomo.opt import check_optimal_termination


@dataclass(frozen=True)
class RoamInputs:
    """Inputs for one run. Price and generation series are hourly and the same length."""

    spot_price: list[float]  # EUR/MWh
    wind_generation: list[float]  # MW available in each hour
    ppa_capacity_mw: float = 100.0
    ppa_price: float = 70.0  # EUR/MWh received for PPA delivery
    import_tariff: float = 10.0  # EUR/MWh added to spot purchases
    export_tariff: float = 1.5  # EUR/MWh deducted from spot exports

    def __post_init__(self) -> None:
        if len(self.spot_price) != len(self.wind_generation):
            raise ValueError("spot_price and wind_generation must have the same length.")
        if not self.spot_price:
            raise ValueError("At least one hour of data is required.")


def build_model(inputs: RoamInputs) -> ConcreteModel:
    """Build the Pyomo LP without solving it."""
    m = ConcreteModel(name="ROAM")
    m.T = RangeSet(0, len(inputs.spot_price) - 1)

    m.wind_to_ppa = Var(m.T, within=NonNegativeReals)
    m.spot_buy = Var(m.T, within=NonNegativeReals)
    m.spot_export = Var(m.T, within=NonNegativeReals)
    m.curtail = Var(m.T, within=NonNegativeReals)

    # Wind balance: every available MW is sent to the PPA, exported or curtailed.
    m.wind_balance = Constraint(
        m.T,
        rule=lambda m, t: (
            m.wind_to_ppa[t] + m.spot_export[t] + m.curtail[t] == inputs.wind_generation[t]
        ),
    )
    # PPA balance: the contracted volume is met from wind plus spot purchases.
    m.ppa_balance = Constraint(
        m.T,
        rule=lambda m, t: m.wind_to_ppa[t] + m.spot_buy[t] == inputs.ppa_capacity_mw,
    )

    def net_revenue(m):
        return sum(
            inputs.ppa_price * inputs.ppa_capacity_mw
            - (inputs.spot_price[t] + inputs.import_tariff) * m.spot_buy[t]
            + (inputs.spot_price[t] - inputs.export_tariff) * m.spot_export[t]
            for t in m.T
        )

    m.objective = Objective(rule=net_revenue, sense=maximize)
    return m


def solve(inputs: RoamInputs, solver_name: str = "appsi_highs") -> dict:
    """Build and solve the model, returning the objective and the hourly dispatch."""
    m = build_model(inputs)
    result = SolverFactory(solver_name).solve(m)
    if not check_optimal_termination(result):
        raise RuntimeError(
            f"Solver did not reach an optimal solution: {result.solver.termination_condition}"
        )

    hourly = [
        {
            "hour": t,
            "spot_price": inputs.spot_price[t],
            "wind_generation": inputs.wind_generation[t],
            "wind_to_ppa": value(m.wind_to_ppa[t]),
            "spot_buy": value(m.spot_buy[t]),
            "spot_export": value(m.spot_export[t]),
            "curtail": value(m.curtail[t]),
        }
        for t in m.T
    ]
    return {"net_revenue": value(m.objective), "hourly": hourly}
