from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
PRICES = [1, 3, 2, 5]
K = 2
SPREAD = 0.9
INP = 'prices = [1, 3, 2, 5], at most 2 transactions'

from dpkit import tabRows, rtbl
P = PRICES; n = len(P)
STATES = [(b, c) for c in range(K, -1, -1) for b in (1, 0)]
HDR = [f"{'B' if b else 'S'},c{c}" for b, c in STATES]
def sv(a, R):
    ind, buy, cap = a
    if ind == n or cap == 0: return 0, ("no days left" if ind == n else "no transactions left") + " → 0"
    if buy:
        b = -P[ind] + R((ind + 1, 0, cap), f"−{P[ind]}"); s = R((ind + 1, 1, cap), "✗")
        return max(b, s), f"max(buy {b}, skip {s}) = {max(b, s)}"
    b = P[ind] + R((ind + 1, 1, cap - 1), f"+{P[ind]}"); s = R((ind + 1, 0, cap), "✗")
    return max(b, s), f"max(sell {b}, hold {s}) = {max(b, s)}"
V = lambda a: {"ind": a[0], "buy": a[1], "cap": a[2]}
def view(c):
    return [rtbl({(k[0], (k[1], k[2])): v for k, v in c.items()}, n, STATES, HDR, name="dp (memo)")]
s1, _ = rec(sv, (0, 1, K), lambda a: f"{a[0]},{a[1]},{a[2]}", "f(ind, buy, cap) tree", vars_fn=V, spread=SPREAD)
s2, _ = rec(sv, (0, 1, K), lambda a: f"{a[0]},{a[1]},{a[2]}", "memo tree: ⚡ = already in dp", memo=True, view=view, vars_fn=V, spread=SPREAD)
def base(i, s): return 0 if (i == n or s[1] == 0) else None
def cell(i, s, get):
    b_, c = s
    if b_:
        x, k = -P[i] + get(i + 1, (0, c)), get(i + 1, (1, c))
        return max(x, k), [(i + 1, (0, c)), (i + 1, (1, c))], f"max(−{P[i]} + {get(i + 1, (0, c))}, {k}) = {max(x, k)}"
    x, k = P[i] + get(i + 1, (1, c - 1)), get(i + 1, (0, c))
    return max(x, k), [(i + 1, (1, c - 1)), (i + 1, (0, c))], f"max({P[i]} + {get(i + 1, (1, c - 1))}, {k}) = {max(x, k)}"
s3, s4 = tabRows(n, STATES, HDR, base, cell, (1, K))
DRY = {"brute": {"input": INP, "steps": s1}, "better": {"input": INP, "steps": s2}, "optimal": {"input": INP, "steps": s3}, "space": {"input": INP, "steps": s4}}
