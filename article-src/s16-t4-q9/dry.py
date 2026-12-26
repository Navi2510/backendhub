from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
from dpkit import tab2
POST = None
SPREAD = 1.0
TX = lambda a: f'{a[0]},{a[1]}'
FV = str
COL = 'T'
C = [1, 2, 5]; N, W = 3, 5
ROOT = (2, 5)
SPREAD = 1.0
INP = 'amount = 5, coins = [1, 2, 5]'

def sv(a, R):
    i, T = a
    if i == 0:
        v = 1 if T % C[0] == 0 else 0
        return v, f"only coin {C[0]}: {T} → {v} way"
    nt = R((i - 1, T), "✗")
    tk = R((i, T - C[i]), f"−{C[i]}") if C[i] <= T else 0
    return nt + tk, f"skip {nt} + use {tk} = {nt + tk}"
def base(T): return 1 if T % C[0] == 0 else 0
def cell(i, T, dp):
    nt = dp[i - 1][T]
    if C[i] <= T:
        tk = dp[i][T - C[i]]
        return nt + tk, [(i - 1, T), (i, T - C[i])], f"dp[{i-1}][{T}] {nt} + dp[{i}][{T - C[i]}] {tk} = {nt + tk}"
    return nt, [(i - 1, T)], f"coin {C[i]} > {T} → {nt}"

V = lambda a: {"i": a[0], COL: a[1]} if isinstance(a, tuple) and len(a) == 2 else {}
LAB = lambda a, v: "=" + FV(v)
def view(c):
    return [board([[COL + "→"] + list(range(W + 1))] + [[f"i={i}"] + [FV(c[(i, t)]) if (i, t) in c else "·" for t in range(W + 1)] for i in range(N)], "dp[i][" + COL + "]")]
s1, _ = rec(sv, ROOT, TX, "recursion tree: node = i," + COL + " · edge ✗ = skip, −x / +v = pick", vars_fn=V, lab_fn=LAB, spread=SPREAD)
s2, _ = rec(sv, ROOT, TX, "memo tree: ⚡ = answer already in dp", memo=True, view=view, vars_fn=V, lab_fn=LAB, spread=SPREAD)
s3, s4 = tab2(N, W, base, cell, fv=FV, col=COL, post=POST)
DRY = {"brute": {"input": INP, "steps": s1}, "better": {"input": INP, "steps": s2}, "optimal": {"input": INP, "steps": s3}, "space": {"input": INP, "steps": s4}}
