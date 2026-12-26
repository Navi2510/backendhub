from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

h = [10, 30, 40, 50, 20]; K = 3
def sv(i, R):
    if i == 0: return 0, "stair 0 → 0"
    parts = []; best = None
    for j in range(1, K + 1):
        if i - j < 0: break
        v = R(i - j, f"{j}") + abs(h[i] - h[i - j]); parts.append(str(v))
        best = v if best is None else min(best, v)
    return best, "min(" + ", ".join(parts) + f") = {best}"
V = lambda i: {"i": i, "k": K, "h[i]": h[i]}
s1, _ = rec(sv, 4, lambda i: f"{i}", "f(i) tree (k = 3): edge = jump size", vars_fn=V, spread=0.7)
s2, _ = rec(sv, 4, lambda i: f"{i}", "memo tree", memo=True, view=lambda c: [board([[c.get((i,), "·") for i in range(5)]], "dp[0..4]")], vars_fn=V)
dp = [None] * 5; dp[0] = 0
s3 = [step(arrays=[arr(h, "heights"), show1(dp, "dp", ok=[0])], check="dp[0] = 0", en="Base.", hi="Base.", title="base")]
for i in range(1, 5):
    c = [(j, dp[i - j] + abs(h[i] - h[i - j])) for j in range(1, K + 1) if i - j >= 0]
    dp[i] = min(v for _, v in c)
    s3.append(step(arrays=[arr(h, "heights", hl=[i]), show1(dp, "dp", hl=[i], ok=[i - j for j, _ in c])], vars={"i": i}, check=f"dp[{i}] = min(" + ", ".join(f"from {i - j}: {v}" for j, v in c) + f") = {dp[i]}", en="Look back up to k stairs.", hi="k stairs tak peeche dekho.", title=f"i = {i}"))
s3.append(step(arrays=[show1(dp, "dp", ok=[4])], vars={"answer": dp[4]}, final=True, en="30.", hi="30."))
DRY = {"brute": {"input": "heights = [10, 30, 40, 50, 20], k = 3", "steps": s1}, "better": {"input": "heights = [10, 30, 40, 50, 20], k = 3", "steps": s2}, "optimal": {"input": "heights = [10, 30, 40, 50, 20], k = 3", "steps": s3}}
