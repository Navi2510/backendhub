from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
P = [0, 1, 3, 4, 6]; C = 3
SPREAD = 0.9
from dpkit import itab, ibrd
def sv(a, R):
    i, j = a
    if i > j: return 0, "no cuts → 0"
    opts = []
    for k in range(i, j + 1):
        opts.append(P[j + 1] - P[i - 1] + R((i, k - 1), f"{P[k]}") + R((k + 1, j), f"{P[k]}"))
    return min(opts), f"piece {P[i-1]}..{P[j+1]} (len {P[j+1]-P[i-1]}): min({', '.join(map(str, opts))}) = {min(opts)}"
def base(i, j): return 0 if i > j else None
def cell(i, j, dp):
    g = lambda a, b: 0 if a > b else dp[(a, b)]
    opts = [(k, P[j + 1] - P[i - 1] + g(i, k - 1) + g(k + 1, j)) for k in range(i, j + 1)]
    v = min(x for _, x in opts)
    deps = [(i, k - 1) for k, _ in opts if k - 1 >= i] + [(k + 1, j) for k, _ in opts if k + 1 <= j]
    return v, deps, f"piece len {P[j+1]-P[i-1]} + best split: " + ", ".join(f"first {P[k]} → {x}" for k, x in opts) + f" → {v}"
V = lambda a: {"i": a[0], "j": a[1]}
def view(c): return [ibrd({k: v for k, v in c.items() if len(k) == 2 and 1 <= k[0] <= 3 and 1 <= k[1] <= 3}, 1, 3, name="dp (memo)")]
s1, _ = rec(sv, (1, 3), lambda a: f'{a[0]},{a[1]}', "f(i, j) tree: edge label = the cut made first / balloon burst last", vars_fn=V, spread=SPREAD)
s2, _ = rec(sv, (1, 3), lambda a: f'{a[0]},{a[1]}', "memo tree", memo=True, view=view, vars_fn=V, spread=SPREAD)
s3, dp = itab(1, 3, base, cell)
s3.append(step(vars={"answer": dp[(1, 3)]}, check=f"answer = dp['(', '1', ',', ' ', '3', ')'] = {dp[(1, 3)]}", final=True, en="Done.", hi="Done."))
DRY = {"brute": {"input": "n = 6, cuts = [1, 3, 4] → pos = [0, 1, 3, 4, 6]", "steps": s1}, "better": {"input": "n = 6, cuts = [1, 3, 4] → pos = [0, 1, 3, 4, 6]", "steps": s2}, "optimal": {"input": "n = 6, cuts = [1, 3, 4] → pos = [0, 1, 3, 4, 6]", "steps": s3}}
