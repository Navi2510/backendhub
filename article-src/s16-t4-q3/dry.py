from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
from dpkit import tab2
POST = None
SPREAD = 1.0
TX = lambda a: f'{a[0]},{a[1]}'
FV = lambda v: 'T' if v else 'F'
COL = 't'
A = [1, 2, 3]; N, W = 3, 6
TOT = 6
ROOT = 'scan'
SPREAD = 0.7
INP = 'arr = [1, 2, 3], total = 6'
TX = lambda a: 'scan s1' if a == 'scan' else f'{a[0]},{a[1]}'

def sv(a, R):
    if a == "scan":
        best = None; ok = []
        for s in range(TOT + 1):
            if R((N - 1, s), f"s1={s}"):
                ok.append(s); d = abs(TOT - 2 * s); best = d if best is None else min(best, d)
        return best, f"possible s1 = {ok} → min |6 − 2·s1| = {best}"
    i, t = a
    if t == 0: return True, "target 0 → true (empty subset)"
    if i == 0: return A[0] == t, f"i = 0: arr[0] = {A[0]} == {t}? → {FV(A[0] == t)}"
    nt = R((i - 1, t), "✗")
    tk = R((i - 1, t - A[i]), f"−{A[i]}") if A[i] <= t else False
    return nt or tk, f"notTake {FV(nt)} || take {FV(tk)}" + ("" if A[i] <= t else f" ({A[i]} > {t}, can't pick)") + f" = {FV(nt or tk)}"
def base(t): return t == 0 or A[0] == t
def cell(i, t, dp):
    if t == 0: return True, [], "target 0 → true"
    nt = dp[i - 1][t]
    if A[i] <= t:
        tk = dp[i - 1][t - A[i]]
        return nt or tk, [(i - 1, t), (i - 1, t - A[i])], f"notTake dp[{i-1}][{t}]={FV(nt)} || take dp[{i-1}][{t - A[i]}]={FV(tk)} → {FV(nt or tk)}"
    return nt, [(i - 1, t)], f"{A[i]} > {t} → only notTake = {FV(nt)}"

def POST(row):
    ok = [s for s in range(W + 1) if row[s]]
    b = min(abs(TOT - 2 * s) for s in ok)
    return b, f"last row true at s1 = {ok} → min |{TOT} − 2·s1| = {b}"

V = lambda a: {"i": a[0], COL: a[1]} if isinstance(a, tuple) and len(a) == 2 else {}
LAB = lambda a, v: "=" + (str(v) if a == "scan" else FV(v))
def view(c):
    return [board([[COL + "→"] + list(range(W + 1))] + [[f"i={i}"] + [FV(c[(i, t)]) if (i, t) in c else "·" for t in range(W + 1)] for i in range(N)], "dp[i][" + COL + "]")]
s1, _ = rec(sv, ROOT, TX, "recursion tree: node = i," + COL + " · edge ✗ = skip, −x / +v = pick", vars_fn=V, lab_fn=LAB, spread=SPREAD)
s2, _ = rec(sv, ROOT, TX, "memo tree: ⚡ = answer already in dp", memo=True, view=view, vars_fn=V, lab_fn=LAB, spread=SPREAD)
s3, s4 = tab2(N, W, base, cell, fv=FV, col=COL, post=POST)
DRY = {"brute": {"input": INP, "steps": s1}, "better": {"input": INP, "steps": s2}, "optimal": {"input": INP, "steps": s3}, "space": {"input": INP, "steps": s4}}
