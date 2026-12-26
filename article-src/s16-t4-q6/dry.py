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
COL = 'w'
WT = [1, 2, 4, 5]; VAL = [5, 4, 8, 6]; N, W = 4, 5
ROOT = (3, 5)
SPREAD = 1.0
INP = 'W = 5, wt = [1, 2, 4, 5], val = [5, 4, 8, 6]'

def sv(a, R):
    i, w = a
    if i == 0:
        v = VAL[0] if WT[0] <= w else 0
        return v, f"item 0 (wt {WT[0]}) {'fits' if WT[0] <= w else 'does not fit'} in {w} → {v}"
    nt = R((i - 1, w), "✗")
    if WT[i] <= w:
        tk = VAL[i] + R((i - 1, w - WT[i]), f"+{VAL[i]}")
        return max(nt, tk), f"max(leave {nt}, take {tk}) = {max(nt, tk)}"
    return nt, f"wt {WT[i]} > {w} → leave {nt}"
def base(w): return VAL[0] if WT[0] <= w else 0
def cell(i, w, dp):
    nt = dp[i - 1][w]
    if WT[i] <= w:
        tk = VAL[i] + dp[i - 1][w - WT[i]]
        return max(nt, tk), [(i - 1, w), (i - 1, w - WT[i])], f"max(leave {nt}, {VAL[i]} + dp[{i-1}][{w - WT[i]}] = {tk}) = {max(nt, tk)}"
    return nt, [(i - 1, w)], f"wt {WT[i]} > {w} → leave {nt}"

V = lambda a: {"i": a[0], COL: a[1]} if isinstance(a, tuple) and len(a) == 2 else {}
LAB = lambda a, v: "=" + FV(v)
def view(c):
    return [board([[COL + "→"] + list(range(W + 1))] + [[f"i={i}"] + [FV(c[(i, t)]) if (i, t) in c else "·" for t in range(W + 1)] for i in range(N)], "dp[i][" + COL + "]")]
s1, _ = rec(sv, ROOT, TX, "recursion tree: node = i," + COL + " · edge ✗ = skip, −x / +v = pick", vars_fn=V, lab_fn=LAB, spread=SPREAD)
s2, _ = rec(sv, ROOT, TX, "memo tree: ⚡ = answer already in dp", memo=True, view=view, vars_fn=V, lab_fn=LAB, spread=SPREAD)
s3, s4 = tab2(N, W, base, cell, fv=FV, col=COL, post=POST)
DRY = {"brute": {"input": INP, "steps": s1}, "better": {"input": INP, "steps": s2}, "optimal": {"input": INP, "steps": s3}, "space": {"input": INP, "steps": s4}}
