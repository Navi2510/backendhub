from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

from dpkit import itab
A = [10, 20, 30, 40, 30]; N = len(A)
def base(i, j): return 0 if i == j else None
def cell(i, j, dp):
    opts = [(k, A[i - 1] * A[k] * A[j] + dp[(i, k)] + dp[(k + 1, j)]) for k in range(i, j)]
    k, v = min(opts, key=lambda x: x[1])
    deps = [(i, k) for k, _ in opts] + [(k + 1, j) for k, _ in opts]
    return v, deps, "min(" + ", ".join(f"k={kk}: {vv}" for kk, vv in opts) + f") = {v}"
s, dp = itab(1, N - 1, base, cell)
s.append(step(vars={"answer": dp[(1, N - 1)]}, check=f"answer = dp[1][{N - 1}] = {dp[(1, N - 1)]}", final=True, en="Done.", hi="Done."))
DRY = {"optimal": {"input": "arr = [10, 20, 30, 40, 30]", "steps": s}}
