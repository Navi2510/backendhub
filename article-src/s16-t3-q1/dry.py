from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

P = [[10, 40, 70], [20, 50, 80], [30, 60, 90]]
def sv(a, R):
    day, last = a
    if day == 0:
        v = max(P[0][t] for t in range(3) if t != last)
        return v, f"day 0, last {last} → best of others = {v}"
    parts = []; best = 0
    for t in range(3):
        if t == last: continue
        x = P[day][t] + R((day - 1, t), f"t{t}"); parts.append(f"{P[day][t]}+…={x}"); best = max(best, x)
    return best, "max(" + ", ".join(parts) + f") = {best}"
V = lambda a: {"day": a[0], "last": a[1]}
s1, _ = rec(sv, (2, 3), lambda a: f"{a[0]},{a[1]}", "f(day, last) tree: edge tK = task K done today", vars_fn=V)
def view(c): return [board([[c.get((d, l), "·") for l in range(4)] for d in range(3)], "dp[day][last]")]
s2, _ = rec(sv, (2, 3), lambda a: f"{a[0]},{a[1]}", "memo tree", memo=True, view=view, vars_fn=V)
dp = [[None] * 4 for _ in range(3)]
for l in range(4): dp[0][l] = max(P[0][t] for t in range(3) if t != l)
s3 = [gstep([board(P, "points"), board(dp, "dp[day][last]", ok=[(0, l) for l in range(4)])], check="row 0: dp[0][last] = best of the other tasks", en="Base row.", hi="Base row.", title="base")]
for d in range(1, 3):
    for l in range(4):
        opts = [(t, P[d][t] + dp[d - 1][t]) for t in range(3) if t != l]
        dp[d][l] = max(v for _, v in opts)
        s3.append(gstep([board(P, "points", hl=[(d, t) for t, _ in opts]), board(dp, "dp[day][last]", hl=[(d, l)], ok=[(d - 1, t) for t, _ in opts])], vars={"day": d, "last": l}, check=f"dp[{d}][{l}] = max(" + ", ".join(f"{P[d][t]}+{dp[d - 1][t]}" for t, _ in opts) + f") = {dp[d][l]}", en="Other tasks only.", hi="Sirf baaki tasks.", title=f"d{d} l{l}"))
s3.append(gstep([board(dp, "dp[day][last]", ok=[(2, 3)])], vars={"answer": dp[2][3]}, final=True, en="210.", hi="210."))
prev = dp[0][:]; s4 = [step(arrays=[arr(prev, "prev")], check="prev = base row", en="Only the previous day.", hi="Sirf pichhla din.", title="base")]
for d in range(1, 3):
    temp = [max(P[d][t] + prev[t] for t in range(3) if t != l) for l in range(4)]
    s4.append(step(arrays=[arr(prev, "prev"), arr(temp, "temp", hl=[0, 1, 2, 3])], vars={"day": d}, check=f"day {d}: temp = {temp} → prev = temp", en="Build the new row from prev.", hi="prev se nayi row.", title=f"day {d}"))
    prev = temp
s4.append(step(arrays=[arr(prev, "prev", ok=[3])], vars={"answer": prev[3]}, final=True, en="210.", hi="210."))
DRY = {"brute": {"input": "points = [[10, 40, 70], [20, 50, 80], [30, 60, 90]]", "steps": s1}, "better": {"input": "points = [[10, 40, 70], [20, 50, 80], [30, 60, 90]]", "steps": s2}, "optimal": {"input": "points = [[10, 40, 70], [20, 50, 80], [30, 60, 90]]", "steps": s3}, "space": {"input": "points = [[10, 40, 70], [20, 50, 80], [30, 60, 90]]", "steps": s4}}
