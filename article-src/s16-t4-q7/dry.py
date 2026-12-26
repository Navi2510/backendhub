from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
from dpkit import tab2
POST = None
SPREAD = 1.0
TX = lambda a: f'{a[0]},{a[1]}'
FV = lambda v: '∞' if v >= 10**9 else str(v)
COL = 'T'
C = [1, 2, 3]; N, W = 3, 4
ROOT = (2, 4)
SPREAD = 1.0
INP = 'coins = [1, 2, 3], amount = 4'
INF = 10**9

def sv(a, R):
    i, T = a
    if i == 0:
        v = T // C[0] if T % C[0] == 0 else INF
        return v, f"only coin {C[0]}: {T} → {FV(v)}"
    nt = R((i - 1, T), "✗")
    tk = 1 + R((i, T - C[i]), f"−{C[i]}") if C[i] <= T else INF
    return min(nt, tk), f"min(skip {FV(nt)}, take {FV(tk)}) = {FV(min(nt, tk))}"
def base(T): return T // C[0] if T % C[0] == 0 else INF
def cell(i, T, dp):
    nt = dp[i - 1][T]
    if C[i] <= T:
        tk = 1 + dp[i][T - C[i]]
        return min(nt, tk), [(i - 1, T), (i, T - C[i])], f"min(dp[{i-1}][{T}] = {FV(nt)}, 1 + dp[{i}][{T - C[i]}] = {FV(tk)}) = {FV(min(nt, tk))}"
    return nt, [(i - 1, T)], f"coin {C[i]} > {T} → {FV(nt)}"

V = lambda a: {"i": a[0], COL: a[1]} if isinstance(a, tuple) and len(a) == 2 else {}
LAB = lambda a, v: "=" + FV(v)
def view(c):
    return [board([[COL + "→"] + list(range(W + 1))] + [[f"i={i}"] + [FV(c[(i, t)]) if (i, t) in c else "·" for t in range(W + 1)] for i in range(N)], "dp[i][" + COL + "]")]
s1, _ = rec(sv, ROOT, TX, "recursion tree: node = i," + COL + " · edge ✗ = skip, −x / +v = pick", vars_fn=V, lab_fn=LAB, spread=SPREAD)
s2, _ = rec(sv, ROOT, TX, "memo tree: ⚡ = answer already in dp", memo=True, view=view, vars_fn=V, lab_fn=LAB, spread=SPREAD)
s3, s4 = tab2(N, W, base, cell, fv=FV, col=COL, post=POST)
DRY = {"brute": {"input": INP, "steps": s1}, "better": {"input": INP, "steps": s2}, "optimal": {"input": INP, "steps": s3}, "space": {"input": INP, "steps": s4}}
