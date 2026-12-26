from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

W = sorted(["a", "b", "ba", "bca", "bda", "bdca"], key=len); n = len(W)
def pred(a, b):
    if len(b) != len(a) + 1: return False
    i = 0
    for c in b:
        if i < len(a) and a[i] == c: i += 1
    return i == len(a)
dp = [1] * n; s = []
for i in range(n):
    ps = [p for p in range(i) if pred(W[p], W[i])]
    for p in ps: dp[i] = max(dp[i], 1 + dp[p])
    s.append(step(arrays=[arr(W, "words (sorted)", hl=[i], ok=ps), arr(dp[:i + 1] + ["·"] * (n - i - 1), "dp", hl=[i])], vars={"word": W[i], "predecessors": [W[p] for p in ps] or "none", "dp[i]": dp[i]}, check=f"'{W[i]}': predecessors {[W[p] for p in ps] or 'none'} → dp = {dp[i]}", en="Green = predecessors.", hi="Green = predecessors.", title=W[i]))
s.append(step(arrays=[arr(dp, "dp")], vars={"answer": max(dp)}, check=f"answer = max dp = {max(dp)}", final=True, en="Done.", hi="Done."))
DRY = {"optimal": {"input": 'words = ["a","b","ba","bca","bda","bdca"]', "steps": s}}
