from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
PRICES = [1, 2, 3, 0, 2]
COOL = True
SPREAD = 0.9
INP = 'prices = [1, 2, 3, 0, 2]'

from dpkit import tabRows, rtbl
P = PRICES; n = len(P)
COOL = globals().get("COOL", False); FEE = globals().get("FEE", 0)
STATES = [1, 0]; HDR = ["buy=1", "buy=0"]
NX = 2 if COOL else 1
def sv(a, R):
    ind, buy = a
    if ind >= n: return 0, "no days left → 0"
    if buy:
        b = -P[ind] + R((ind + 1, 0), f"−{P[ind]}"); s = R((ind + 1, 1), "✗")
        return max(b, s), f"max(buy {b}, skip {s}) = {max(b, s)}"
    b = P[ind] - FEE + R((ind + NX, 1), f"+{P[ind]}" + (f"−{FEE}" if FEE else "")); s = R((ind + 1, 0), "✗")
    return max(b, s), f"max(sell {b}, hold {s}) = {max(b, s)}"
V = lambda a: {"ind": a[0], "buy": a[1], "price": P[a[0]] if a[0] < n else "—"}
def view(c):
    return [rtbl({k: v for k, v in c.items() if k[0] <= n}, n, STATES, HDR, name="dp (memo)")]
s1, _ = rec(sv, (0, 1), lambda a: f"{a[0]},{a[1]}", "f(ind, buy) tree: node = ind,buy (1 = may buy, 0 = holding)", vars_fn=V, spread=SPREAD)
s2, _ = rec(sv, (0, 1), lambda a: f"{a[0]},{a[1]}", "memo tree: ⚡ = already in dp", memo=True, view=view, vars_fn=V, spread=SPREAD)
def base(i, s): return 0 if i == n else None
def cell(i, s, get):
    g = lambda r, c: 0 if r > n else get(r, c)
    if s == 1:
        b, k = -P[i] + g(i + 1, 0), g(i + 1, 1)
        return max(b, k), [(i + 1, 0), (i + 1, 1)], f"max(−{P[i]} + {g(i + 1, 0)}, {k}) = {max(b, k)}"
    b, k = P[i] - FEE + g(i + NX, 1), g(i + 1, 0)
    deps = ([(i + NX, 1)] if i + NX <= n else []) + [(i + 1, 0)]
    return max(b, k), deps, f"max({P[i]}{'−' + str(FEE) if FEE else ''} + {g(i + NX, 1)}, {k}) = {max(b, k)}"
s3, s4 = tabRows(n, STATES, HDR, base, cell, 1)
DRY = {"brute": {"input": INP, "steps": s1}, "better": {"input": INP, "steps": s2}, "optimal": {"input": INP, "steps": s3}, "space": {"input": INP, "steps": s4}}
