from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
A = [1, 3, 1, 5, 1]
SPREAD = 0.9
from dpkit import itab, ibrd
def sv(a, R):
    i, j = a
    if i > j: return 0, "empty → 0"
    opts = []
    for k in range(i, j + 1):
        opts.append(A[i - 1] * A[k] * A[j + 1] + R((i, k - 1), f"{A[k]}") + R((k + 1, j), f"{A[k]}"))
    return max(opts), f"max({', '.join(map(str, opts))}) = {max(opts)}"
def base(i, j): return 0 if i > j else None
def cell(i, j, dp):
    g = lambda a, b: 0 if a > b else dp[(a, b)]
    opts = [(k, A[i - 1] * A[k] * A[j + 1] + g(i, k - 1) + g(k + 1, j)) for k in range(i, j + 1)]
    v = max(x for _, x in opts)
    deps = [(i, k - 1) for k, _ in opts if k - 1 >= i] + [(k + 1, j) for k, _ in opts if k + 1 <= j]
    return v, deps, ", ".join(f"last {A[k]}: {A[i-1]}·{A[k]}·{A[j+1]} + … = {x}" for k, x in opts) + f" → {v}"
V = lambda a: {"i": a[0], "j": a[1]}
def view(c): return [ibrd({k: v for k, v in c.items() if len(k) == 2 and 1 <= k[0] <= 3 and 1 <= k[1] <= 3}, 1, 3, name="dp (memo)")]
s1, _ = rec(sv, (1, 3), lambda a: f'{a[0]},{a[1]}', "f(i, j) tree: edge label = the cut made first / balloon burst last", vars_fn=V, spread=SPREAD)
s2, _ = rec(sv, (1, 3), lambda a: f'{a[0]},{a[1]}', "memo tree", memo=True, view=view, vars_fn=V, spread=SPREAD)
s3, dp = itab(1, 3, base, cell)
s3.append(step(vars={"answer": dp[(1, 3)]}, check=f"answer = dp['(', '1', ',', ' ', '3', ')'] = {dp[(1, 3)]}", final=True, en="Done.", hi="Done."))
DRY = {"brute": {"input": "nums = [3, 1, 5] → a = [1, 3, 1, 5, 1]", "steps": s1}, "better": {"input": "nums = [3, 1, 5] → a = [1, 3, 1, 5, 1]", "steps": s2}, "optimal": {"input": "nums = [3, 1, 5] → a = [1, 3, 1, 5, 1]", "steps": s3}}
