from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

h = [10, 20, 30, 10]
def sv(i, R):
    if i == 0: return 0, "stair 0 → 0"
    a = R(i - 1, "1"); one = a + abs(h[i] - h[i - 1])
    if i > 1:
        b = R(i - 2, "2"); two = b + abs(h[i] - h[i - 2])
        return min(one, two), f"min({a}+{abs(h[i] - h[i - 1])}, {b}+{abs(h[i] - h[i - 2])}) = min({one}, {two}) = {min(one, two)}"
    return one, f"{a} + |{h[i]}−{h[i - 1]}| = {one}"
V = lambda i: {"i": i, "h[i]": h[i]}
s1, _ = rec(sv, 3, lambda i: f"{i}", "f(i) tree: node = stair, edge = jump size, label = min energy", vars_fn=V)
s2, _ = rec(sv, 3, lambda i: f"{i}", "memo tree", memo=True, view=lambda c: [board([[c.get((i,), "·") for i in range(4)]], "dp[0..3]")], vars_fn=V)
dp = [None] * 4; dp[0] = 0
s3 = [step(arrays=[arr(h, "heights"), show1(dp, "dp", ok=[0])], check="dp[0] = 0", en="Base.", hi="Base.", title="base")]
for i in range(1, 4):
    one = dp[i - 1] + abs(h[i] - h[i - 1]); two = dp[i - 2] + abs(h[i] - h[i - 2]) if i > 1 else None
    dp[i] = one if two is None else min(one, two)
    s3.append(step(arrays=[arr(h, "heights", hl=[i]), show1(dp, "dp", hl=[i], ok=[i - 1] + ([i - 2] if i > 1 else []))], vars={"i": i, "one": one, "two": "∞" if two is None else two}, check=f"dp[{i}] = " + (f"min({dp[i - 1] if True else 0}+{abs(h[i] - h[i - 1])}, {dp[i - 2]}+{abs(h[i] - h[i - 2])}) = {dp[i]}" if two is not None else f"dp[0] + |{h[1]}−{h[0]}| = {dp[i]}"), en="Both jumps into i.", hi="i me dono jumps.", title=f"i = {i}"))
s3.append(step(arrays=[show1(dp, "dp", ok=[3])], vars={"answer": dp[3]}, final=True, en="20.", hi="20."))
s4 = []; p = p2 = 0
for i in range(1, 4):
    one = p + abs(h[i] - h[i - 1]); two = p2 + abs(h[i] - h[i - 2]) if i > 1 else None
    c = one if two is None else min(one, two)
    s4.append(step(arrays=[arr(h, "heights", hl=[i])], vars={"i": i, "prev2": p2, "prev": p, "one": one, "two": "∞" if two is None else two, "cur": c}, changed=["cur"], check=f"cur = {c}; prev2 = {p}, prev = {c}", en="Slide.", hi="Khiskao.", title=f"i = {i}"))
    p2, p = p, c
s4.append(step(vars={"answer": p}, final=True, en="20.", hi="20."))
DRY = {"brute": {"input": "heights = [10, 20, 30, 10]", "steps": s1}, "better": {"input": "heights = [10, 20, 30, 10]", "steps": s2}, "optimal": {"input": "heights = [10, 20, 30, 10]", "steps": s3}, "space": {"input": "heights = [10, 20, 30, 10]", "steps": s4}}
