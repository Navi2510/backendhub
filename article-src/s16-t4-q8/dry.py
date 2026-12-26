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
COL = 't'
A = [1, 1, 1, 1, 1]; N, W = 5, 1
ROOT = (4, 1)
SPREAD = 1.0
INP = 'nums = [1,1,1,1,1], target = 3 → total 5, N = 1'

def sv(a, R):
    i, t = a
    if i == 0:
        v = 2 if (t == 0 and A[0] == 0) else (1 if (t == 0 or t == A[0]) else 0)
        return v, f"i = 0, t = {t}, arr[0] = {A[0]} → {v}"
    nt = R((i - 1, t), "✗")
    tk = R((i - 1, t - A[i]), f"−{A[i]}") if A[i] <= t else 0
    return nt + tk, f"notTake {nt} + take {tk}" + ("" if A[i] <= t else f" ({A[i]} > {t})") + f" = {nt + tk}"
def base(t): return 2 if (t == 0 and A[0] == 0) else (1 if (t == 0 or t == A[0]) else 0)
def cell(i, t, dp):
    nt = dp[i - 1][t]
    if A[i] <= t:
        tk = dp[i - 1][t - A[i]]
        return nt + tk, [(i - 1, t), (i - 1, t - A[i])], f"notTake {nt} + take dp[{i-1}][{t - A[i]}] {tk} = {nt + tk}"
    return nt, [(i - 1, t)], f"{A[i]} > {t} → notTake {nt}"

V = lambda a: {"i": a[0], COL: a[1]} if isinstance(a, tuple) and len(a) == 2 else {}
LAB = lambda a, v: "=" + FV(v)
def view(c):
    return [board([[COL + "→"] + list(range(W + 1))] + [[f"i={i}"] + [FV(c[(i, t)]) if (i, t) in c else "·" for t in range(W + 1)] for i in range(N)], "dp[i][" + COL + "]")]
s1, _ = rec(sv, ROOT, TX, "recursion tree: node = i," + COL + " · edge ✗ = skip, −x / +v = pick", vars_fn=V, lab_fn=LAB, spread=SPREAD)
s2, _ = rec(sv, ROOT, TX, "memo tree: ⚡ = answer already in dp", memo=True, view=view, vars_fn=V, lab_fn=LAB, spread=SPREAD)
s3, s4 = tab2(N, W, base, cell, fv=FV, col=COL, post=POST)
DRY = {"brute": {"input": INP, "steps": s1}, "better": {"input": INP, "steps": s2}, "optimal": {"input": INP, "steps": s3}, "space": {"input": INP, "steps": s4}}
