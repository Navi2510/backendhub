from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
ARR = [10, 20, 30, 40]

from dpkit import itab, ibrd
A = ARR; N = len(A)
def sv(a, R):
    i, j = a
    if i == j: return 0, "single matrix → 0"
    best = None; parts = []
    for k in range(i, j):
        c = A[i - 1] * A[k] * A[j] + R((i, k), f"k={k}") + R((k + 1, j), f"k={k}")
        parts.append(c); best = c if best is None else min(best, c)
    return best, "min(" + ", ".join(map(str, parts)) + f") = {best}"
V = lambda a: {"i": a[0], "j": a[1], "matrices": f"A{a[0]}..A{a[1]}"}
def view(c): return [ibrd(c, 1, N - 1, name="dp (memo)")]

s1, _ = rec(sv, (1, N - 1), lambda a: f"{a[0]},{a[1]}", "f(i, j) tree: edge k = split point", vars_fn=V)
s2, _ = rec(sv, (1, N - 1), lambda a: f"{a[0]},{a[1]}", "memo tree", memo=True, view=view, vars_fn=V)
DRY = {"brute": {"input": "arr = [10, 20, 30, 40]", "steps": s1}, "better": {"input": "arr = [10, 20, 30, 40]", "steps": s2}}
