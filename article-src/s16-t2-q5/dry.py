from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

a = [2, 3, 2, 4]
def mk(lo):
    def sv(i, R):
        if i == lo: return a[lo], f"i = lo = {lo} → {a[lo]}"
        if i < lo: return 0, "before range → 0"
        p = R(i - 2, f"+{a[i]}"); q = R(i - 1, "✗")
        return max(a[i] + p, q), f"max({a[i]}+{p}, {q}) = {max(a[i] + p, q)}"
    return sv
A1, ra = rec(mk(0), 2, lambda i: f"{i}", "range [0..2] (last house removed)", vars_fn=lambda i: {"i": i, "lo": 0})
A2, rb = rec(mk(1), 3, lambda i: f"{i}", "range [1..3] (first house removed)", vars_fn=lambda i: {"i": i, "lo": 1})
s1 = A1 + A2 + [step(vars={"without last": ra, "without first": rb, "answer": max(ra, rb)}, final=True, en="max of the two ranges.", hi="Dono ranges ka max.")]
M1, _ = rec(mk(0), 2, lambda i: f"{i}", "memo, range [0..2]", memo=True, vars_fn=lambda i: {"i": i})
M2, _ = rec(mk(1), 3, lambda i: f"{i}", "memo, range [1..3]", memo=True, vars_fn=lambda i: {"i": i})
s2 = M1 + M2 + [step(vars={"answer": max(ra, rb)}, final=True, en="7.", hi="7.")]
s3 = []
for lo, hi in ((1, 3), (0, 2)):
    p, p2 = a[lo], 0
    s3.append(step(arrays=[arr(a, "nums", hl=list(range(lo, hi + 1)))], vars={"range": f"{lo}..{hi}", "prev": p, "prev2": p2}, check=f"linear({lo}, {hi}): prev = a[{lo}] = {p}", en="Start a range.", hi="Range shuru.", title=f"range {lo}..{hi}"))
    for i in range(lo + 1, hi + 1):
        c = max(a[i] + p2, p)
        s3.append(step(arrays=[arr(a, "nums", hl=[i])], vars={"i": i, "prev2": p2, "prev": p, "cur": c}, changed=["cur"], check=f"cur = max({a[i]} + {p2}, {p}) = {c}", en="Slide.", hi="Khiskao.", title=f"i = {i}"))
        p2, p = p, c
s3.append(step(vars={"linear(1,3)": rb, "linear(0,2)": ra, "answer": max(ra, rb)}, final=True, en="7.", hi="7."))
DRY = {"brute": {"input": "nums = [2, 3, 2, 4]", "steps": s1}, "better": {"input": "nums = [2, 3, 2, 4]", "steps": s2}, "optimal": {"input": "nums = [2, 3, 2, 4]", "steps": s3}}
