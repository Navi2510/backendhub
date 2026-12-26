from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
X = [1, 15, 7, 9]; N = 4; K = 2
INP = 'arr = [1, 15, 7, 9], k = 2'
FINAL = lambda v: v
FNOTE = lambda v: str(v)
def sv(a, R):
    i = a
    if i == N: return 0, "nothing left → 0"
    opts = []; mx = -1
    for j in range(i, min(N, i + K)):
        mx = max(mx, X[j]); opts.append((j - i + 1, mx, (j - i + 1) * mx + R(j + 1, f"len {j - i + 1}")))
    v = max(x for *_, x in opts)
    return v, ", ".join(f"len {l}: {l}·{m} + … = {x}" for l, m, x in opts) + f" → {v}"
V = lambda a: {"i": a}
def view(c): return [show1([c.get((k,)) for k in range(N + 1)], "dp (memo)")]
s1, _ = rec(sv, 0, lambda a: str(a), "f(i) tree: edge = end of the first part", vars_fn=V, spread=0.9)
s2, _ = rec(sv, 0, lambda a: str(a), "memo tree", memo=True, view=view, vars_fn=V, spread=0.9)
for ss in (s1, s2):
    vv = ss[-1]["vars"]["answer"]; ss[-1]["vars"] = {"answer": FINAL(vv)}; ss[-1]["check"] = f"answer = {FNOTE(vv)}"
dp = [None] * (N + 1); dp[N] = 0
s3 = [step(arrays=[show1(dp, "dp", ok=[N])], check="dp[n] = 0", en="Base.", hi="Base.", title="base")]
for i in range(N - 1, -1, -1):
    v, why, ok = (max((j - i + 1) * max(X[i:j + 1]) + dp[j + 1] for j in range(i, min(N, i + K))), ', '.join(f'len {j-i+1}: {j-i+1}·{max(X[i:j+1])} + {dp[j+1]}' for j in range(i, min(N, i + K))), [j + 1 for j in range(i, min(N, i + K))])
    dp[i] = v
    s3.append(step(arrays=[arr(list(X), "input", hl=[i]), show1(dp, "dp", hl=[i], ok=ok)], vars={"i": i}, check=f"dp[{i}] = {why}", en="Looks only to the right.", hi="Sirf right dekhta.", title=f"i = {i}"))
s3.append(step(arrays=[show1(dp, "dp", ok=[0])], vars={"answer": FINAL(dp[0])}, check=f"answer = {FNOTE(dp[0])}", final=True, en="Done.", hi="Done."))
DRY = {"brute": {"input": INP, "steps": s1}, "better": {"input": INP, "steps": s2}, "optimal": {"input": INP, "steps": s3}}
