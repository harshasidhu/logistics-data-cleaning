"""Independent check of notebooks/05_network_optimization.ipynb.

Does not use solve_network() or a yes/no solver. It lists all 63 non-empty sets of open sites,
solves the shipping part of each one with linprog, and picks the cheapest.
Run from anywhere:  python src/verify_network.py
"""
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import linprog

DATA = Path(__file__).resolve().parents[1] / "data" / "processed" / "dataco_clean.csv"
MARKETS = ["USCA", "LATAM", "Europe", "Africa", "Pacific Asia"]
LETTERS = "MLRDSP"          # Miami, Los Angeles, Rotterdam, Dubai, Singapore, Sao Paulo
COST = np.array([[3, 4, 10, 14, 16], [3, 6, 11, 15, 12], [9, 11, 3, 6, 12],
                 [12, 13, 6, 5, 7], [13, 11, 11, 8, 3], [9, 3, 9, 11, 16]], float)
DAYS = np.array([[2, 3, 6, 8, 9], [2, 5, 7, 9, 6], [6, 7, 2, 4, 8],
                 [8, 8, 4, 3, 5], [9, 10, 8, 5, 2], [6, 2, 7, 8, 10]])
FIXED = np.array([300, 320, 340, 260, 280, 240]) * 1000.0
CAP = np.array([160, 160, 160, 120, 120, 120]) * 365.0
NETWORKS = [list(c) for k in range(1, 7) for c in combinations(range(6), k)]


def shipping(net, demand, max_days=99):
    """Cheapest shipping cost when exactly these sites are open, or None if impossible."""
    if CAP[net].sum() < demand.sum():
        return None
    n = len(net)
    ship, receive = np.zeros((n, n * 5)), np.zeros((5, n * 5))
    for a in range(n):
        ship[a, a * 5:a * 5 + 5] = 1
        receive[range(5), range(a * 5, a * 5 + 5)] = 1
    bounds = [(0, None if d <= max_days else 0) for d in DAYS[net].ravel()]
    r = linprog(COST[net].ravel(), A_ub=ship, b_ub=CAP[net], A_eq=receive, b_eq=demand, bounds=bounds)
    return r.fun if r.success else None


def cheapest(demand, max_days=99, fixed_mult=1.0, ship_mult=1.0, survive_loss=False):
    found = []
    for net in NETWORKS:
        if survive_loss and any(CAP[[i for i in net if i != f]].sum() < demand.sum() for f in net):
            continue
        s = shipping(net, demand, max_days)
        if s is not None:
            found.append((round(s * ship_mult + FIXED[net].sum() * fixed_mult), "".join(LETTERS[i] for i in net)))
    return min(found) if found else ("impossible", "-")


def main():
    date = "order date (DateOrders)"
    df = pd.read_csv(DATA, usecols=[date, "Market", "Order Item Quantity"], parse_dates=[date])
    df = df[df[date] < "2017-10-01"]
    daily = (df.groupby([df[date].dt.normalize(), "Market"])["Order Item Quantity"].sum()
               .unstack().asfreq("D").fillna(0)[MARKETS])
    demand = (daily.mean() * 365).round().values

    print("Baseline:          ", *cheapest(demand))
    for t in (2, 3, 4, 5, 6):
        print(f"Max {t} days:        ", *cheapest(demand, max_days=t))
    print("Survives any loss: ", *cheapest(demand, survive_loss=True))
    for g in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
        print(f"Demand +{g:.0%}:       ", *cheapest(demand * (1 + g)))
    grid = [cheapest(demand, fixed_mult=f, ship_mult=s)[1]
            for f in (.6, .8, 1, 1.2, 1.4, 1.6) for s in (.6, .8, 1, 1.2, 1.4, 1.6)]
    print("Cost grid:          MRS wins", grid.count("MRS"), "of", len(grid), "| winners:", sorted(set(grid)))
    for year, d in daily.groupby(daily.index.year):
        print(f"Mix of {year}:       ", *cheapest(d.mean().values * 365))
    months = daily.resample("MS").mean().values * 365
    for name, net in (("MRS", [0, 2, 4]), ("MRSP", [0, 2, 4, 5])):
        print(f"{name} on real months:", round(np.mean([shipping(net, m) for m in months]) + FIXED[net].sum()))


if __name__ == "__main__":
    main()
