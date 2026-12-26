from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

def sv(n, R):
    if n <= 1: return 1, f"n = {n} ≤ 1 → 1"
    a = R(n - 1, "1"); b = R(n - 2, "2")
    return a + b, f"f({n - 1}) + f({n - 2}) = {a} + {b} = {a + b}"
s1, _ = rec(sv, 4, lambda n: f"{n}", "f(n) tree: node = n, edge = last jump, label = ways", vars_fn=lambda n: {"n": n})
s2, _ = rec(sv, 4, lambda n: f"{n}", "memo tree: ⚡ = taken from dp", memo=True, view=lambda c: [board([[c.get((i,), "·") for i in range(5)]], "dp[0..4]")], vars_fn=lambda n: {"n": n})
dp = [None] * 5; dp[0] = dp[1] = 1
s3 = [step(arrays=[show1(dp, "dp", ok=[0, 1])], check="base dp[0] = dp[1] = 1", en="Base.", hi="Base.", title="base")]
for i in range(2, 5):
    dp[i] = dp[i - 1] + dp[i - 2]
    s3.append(step(arrays=[show1(dp, "dp", hl=[i], ok=[i - 1, i - 2])], vars={"i": i}, check=f"dp[{i}] = dp[{i - 1}] + dp[{i - 2}] = {dp[i - 1]} + {dp[i - 2]} = {dp[i]}", en="Sum of the two left cells.", hi="Left ki do cells ka sum.", title=f"i = {i}"))
s3.append(step(arrays=[show1(dp, "dp", ok=[4])], vars={"answer": dp[4]}, final=True, en="5 ways.", hi="5 tareeke."))
s4 = []; p2 = p = 1
for i in range(2, 5):
    c = p + p2
    s4.append(step(vars={"i": i, "prev2": p2, "prev": p, "cur": c}, changed=["cur"], check=f"cur = {p} + {p2} = {c}; prev2 = {p}, prev = {c}", en="Slide.", hi="Khiskao.", title=f"i = {i}"))
    p2, p = p, c
s4.append(step(vars={"answer": p}, final=True, en="O(1) space.", hi="O(1) space."))
DRY = {"brute": {"input": "n = 4", "steps": s1}, "better": {"input": "n = 4", "steps": s2}, "optimal": {"input": "n = 4", "steps": s3}, "space": {"input": "n = 4", "steps": s4}}
