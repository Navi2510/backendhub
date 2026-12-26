from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

a = [2, 1, 4, 9]
def sv(i, R):
    if i == 0: return a[0], f"i = 0 → a[0] = {a[0]}"
    if i < 0: return 0, "before start → 0"
    p = R(i - 2, f"+{a[i]}"); pick = a[i] + p
    q = R(i - 1, "✗")
    return max(pick, q), f"max({a[i]}+{p}, {q}) = {max(pick, q)}"
V = lambda i: {"i": i, "a[i]": a[i] if i >= 0 else "–"}
s1, _ = rec(sv, 3, lambda i: f"{i}", "f(i) tree: +x = pick (jump to i-2), ✗ = skip (i-1)", vars_fn=V)
s2, _ = rec(sv, 3, lambda i: f"{i}", "memo tree", memo=True, view=lambda c: [board([[c.get((i,), "·") for i in range(4)]], "dp[0..3]")], vars_fn=V)
dp = [None] * 4; dp[0] = a[0]
s3 = [step(arrays=[arr(a, "nums"), show1(dp, "dp", ok=[0])], check=f"dp[0] = {a[0]}", en="Base.", hi="Base.", title="base")]
for i in range(1, 4):
    pick = a[i] + (dp[i - 2] if i > 1 else 0); dp[i] = max(pick, dp[i - 1])
    s3.append(step(arrays=[arr(a, "nums", hl=[i]), show1(dp, "dp", hl=[i], ok=[i - 1] + ([i - 2] if i > 1 else []))], vars={"i": i, "pick": pick, "notPick": dp[i - 1]}, check=f"dp[{i}] = max({a[i]} + {dp[i - 2] if i > 1 else 0}, {dp[i - 1]}) = {dp[i]}", en="Pick vs skip.", hi="Pick vs skip.", title=f"i = {i}"))
s3.append(step(arrays=[show1(dp, "dp", ok=[3])], vars={"answer": dp[3]}, final=True, en="11.", hi="11."))
s4 = []; p, p2 = a[0], 0
for i in range(1, 4):
    c = max(a[i] + p2, p)
    s4.append(step(arrays=[arr(a, "nums", hl=[i])], vars={"i": i, "prev2": p2, "prev": p, "cur": c}, changed=["cur"], check=f"cur = max({a[i]} + {p2}, {p}) = {c}", en="Slide.", hi="Khiskao.", title=f"i = {i}"))
    p2, p = p, c
s4.append(step(vars={"answer": p}, final=True, en="11.", hi="11."))
DRY = {"brute": {"input": "nums = [2, 1, 4, 9]", "steps": s1}, "better": {"input": "nums = [2, 1, 4, 9]", "steps": s2}, "optimal": {"input": "nums = [2, 1, 4, 9]", "steps": s3}, "space": {"input": "nums = [2, 1, 4, 9]", "steps": s4}}
