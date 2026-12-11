"""Run a four-hour demo case: python -m roam"""

import pandas as pd

from .model import RoamInputs, solve

demo = RoamInputs(
    spot_price=[45.0, 80.0, -5.0, 120.0],
    wind_generation=[150.0, 60.0, 200.0, 0.0],
)
out = solve(demo)
print(f"Net revenue: {out['net_revenue']:,.2f} EUR\n")
print(pd.DataFrame(out["hourly"]).round(2).to_string(index=False))
