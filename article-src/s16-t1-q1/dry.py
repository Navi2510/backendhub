from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

def sv(n, R):
    if n <= 1: return n, f"base → {n}"
    a = R(n - 1, "n-1"); b = R(n - 2, "n-2")
    return a + b, f"f({n - 1}) + f({n - 2}) = {a} + {b} = {a + b}"

s, _ = rec(sv, 5, lambda n: f"f{n}", "fib recursion tree: label = returned value", vars_fn=lambda n: {"n": n})
m, _ = rec(sv, 5, lambda n: f"f{n}", "memoized tree: ⚡ = answer taken from dp", memo=True, view=lambda c: [board([[c.get((i,), "·") for i in range(6)]], "dp[0..5]")], vars_fn=lambda n: {"n": n})
dp = [None] * 6; dp[0], dp[1] = 0, 1
tb = [step(arrays=[show1(dp, "dp", ok=[0, 1])], check="base: dp[0] = 0, dp[1] = 1", en="Base cases.", hi="Base cases.", title="base")]
for i in range(2, 6):
    dp[i] = dp[i - 1] + dp[i - 2]
    tb.append(step(arrays=[show1(dp, "dp", hl=[i], ok=[i - 1, i - 2])], vars={"i": i}, check=f"dp[{i}] = dp[{i - 1}] + dp[{i - 2}] = {dp[i - 1]} + {dp[i - 2]} = {dp[i]}", en="Read the two filled cells on the left.", hi="Left ki do bhari cells padho.", title=f"i = {i}"))
tb.append(step(arrays=[show1(dp, "dp", ok=[5])], vars={"answer": dp[5]}, final=True, en="dp[5] = 5.", hi="dp[5] = 5."))
sp = []; p2, p = 0, 1
for i in range(2, 6):
    c = p + p2
    sp.append(step(vars={"i": i, "prev2": p2, "prev": p, "cur": c}, changed=["cur"], check=f"cur = prev + prev2 = {p} + {p2} = {c}; then prev2 = {p}, prev = {c}", en="Slide the window.", hi="Window khiskao.", title=f"i = {i}"))
    p2, p = p, c
sp.append(step(vars={"answer": p}, final=True, en="Two variables only.", hi="Sirf do variables."))
DRY = {"rec": {"input": "n = 5", "steps": s}, "memo": {"input": "n = 5", "steps": m}, "tab": {"input": "n = 5", "steps": tb}, "space": {"input": "n = 5", "steps": sp}}
