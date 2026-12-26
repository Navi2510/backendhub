from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

A = [10, 9, 2, 5, 3, 7, 101, 18]
t = []; s = []
for x in A:
    lo = 0; hi = len(t)
    while lo < hi:
        m = (lo + hi) // 2
        if t[m] < x: lo = m + 1
        else: hi = m
    if lo == len(t):
        t.append(x); why = f"{x} > every tail → append; LIS length {len(t)}"
    else:
        old = t[lo]; t[lo] = x; why = f"first tail ≥ {x} is {old} at {lo} → replace with {x} (length stays {len(t)})"
    s.append(step(arrays=[arr(A, "nums", hl=[A.index(x)]), arr(t[:], "tails", hl=[lo])], vars={"x": x, "pos": lo, "len": len(t)}, check=why, en="tails stays sorted.", hi="tails sorted rehta.", title=f"x = {x}"))
s.append(step(arrays=[arr(t, "tails")], vars={"answer": len(t)}, check=f"length = {len(t)} (tails {t} is not itself an LIS)", final=True, en="Done.", hi="Done."))
DRY = {"optimal": {"input": "nums = [10, 9, 2, 5, 3, 7, 101, 18]", "steps": s}}
