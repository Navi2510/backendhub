from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
AA = [1, 16, 7, 8, 4]
AA = sorted(AA)
NM = 'sorted nums'
INP = 'nums = [1, 16, 7, 8, 4] → sorted [1, 4, 7, 8, 16]'
WHAT = 'divisor'
COND = lambda x, y: y % x == 0

A = AA; n = len(A)
dp = [1] * n; par = list(range(n)); last = 0; s = []
for i in range(n):
    for p in range(i):
        if COND(A[p], A[i]) and 1 + dp[p] > dp[i]:
            dp[i] = 1 + dp[p]; par[i] = p
    if dp[i] > dp[last]: last = i
    s.append(step(arrays=[arr(A, NM, hl=[i], ok=[p for p in range(i) if COND(A[p], A[i])]), arr(dp[:i + 1] + ["·"] * (n - i - 1), "dp", hl=[i]), arr(par[:i + 1] + ["·"] * (n - i - 1), "parent", hl=[i])], vars={"i": i, "dp[i]": dp[i], "parent[i]": par[i], "best end": last}, check=f"i = {i} ({A[i]}): best earlier {WHAT} gives dp = {dp[i]}, parent = {par[i]}", en="Green = earlier elements allowed before this one.", hi="Green = pehle ke allowed elements.", title=f"i = {i}"))
out = [A[last]]; k = last; path = [k]
while par[k] != k:
    k = par[k]; out.append(A[k]); path.append(k)
    s.append(step(arrays=[arr(A, NM, ok=path), arr(par, "parent", hl=[k])], vars={"collected": out[:]}, check=f"follow parent → index {k} ({A[k]})", en="Walk back via parent.", hi="parent se peeche.", title="backtrack"))
s.append(step(arrays=[arr(A, NM, ok=path)], vars={"answer": list(reversed(out))}, check=f"reverse → {list(reversed(out))}", final=True, en="Done.", hi="Done."))
DRY = {"optimal": {"input": INP, "steps": s}}
