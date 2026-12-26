from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

from dpkit import tabRows, rtbl
A = [3, 1, 2, 4]; n = 4
STATES = [-1, 0, 1, 2, 3]; HDR = ["prev=-1"] + [f"prev={p}" for p in range(n)]
def sv(a, R):
    ind, prev = a
    if ind == n: return 0, "array over → 0"
    s = R((ind + 1, prev), "✗")
    if prev == -1 or A[ind] > A[prev]:
        t = 1 + R((ind + 1, ind), f"+{A[ind]}")
        return max(s, t), f"max(skip {s}, take {t}) = {max(s, t)}"
    return s, f"{A[ind]} ≤ {A[prev]} → can't take; skip {s}"
V = lambda a: {"ind": a[0], "prev": a[1], "nums[ind]": A[a[0]] if a[0] < n else "—", "last taken": A[a[1]] if a[1] >= 0 else "none"}
def view(c): return [rtbl(c, n, STATES, HDR, name="dp (memo)")]
s1, _ = rec(sv, (0, -1), lambda a: f"{a[0]},{a[1]}", "f(ind, prev) tree: ✗ = skip, +x = take", vars_fn=V, spread=0.9)
s2, _ = rec(sv, (0, -1), lambda a: f"{a[0]},{a[1]}", "memo tree: ⚡ = already in dp", memo=True, view=view, vars_fn=V, spread=0.9)
def base(i, p):
    if i == n: return 0
    if p >= i: return "—"
    return None
def cell(i, p, get):
    s = get(i + 1, p)
    if p == -1 or A[i] > A[p]:
        t = 1 + get(i + 1, i)
        return max(s, t), [(i + 1, p), (i + 1, i)], f"max(skip {s}, 1 + dp[{i+1}][prev={i}] = {t}) = {max(s, t)}"
    return s, [(i + 1, p)], f"{A[i]} ≤ {A[p]} → skip {s}"
s3, s4 = tabRows(n, STATES, HDR, base, cell, -1, base_note="row ind = n → 0; cells with prev ≥ ind can never happen (—)")
DRY = {"brute": {"input": "nums = [3, 1, 2, 4]", "steps": s1}, "better": {"input": "nums = [3, 1, 2, 4]", "steps": s2}, "optimal": {"input": "nums = [3, 1, 2, 4]", "steps": s3}, "space": {"input": "nums = [3, 1, 2, 4]", "steps": s4}}
