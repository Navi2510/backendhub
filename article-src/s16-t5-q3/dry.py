from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
from dpkit import tabS, stbl
S1, S2 = 'abcd', 'zbcd'; N, M = 4, 4
INP = 's1 = "abcd", s2 = "zbcd"'
BEST = [0]
s1 = []
for i in range(N):
    for j in range(M):
        l = 0
        while i + l < N and j + l < M and S1[i + l] == S2[j + l]: l += 1
        BEST[0] = max(BEST[0], l)
        if l or (i == 0 and j == 0):
            s1.append(step(arrays=[arr(list(S1), "s1", hl=list(range(i, i + l)) or [i]), arr(list(S2), "s2", hl=list(range(j, j + l)) or [j])], vars={"i": i, "j": j, "len": l, "ans": BEST[0]}, check=f"start ({i},{j}): match length {l} → ans = {BEST[0]}", en="Extend while equal.", hi="Same tak badhao.", title=f"({i},{j})"))
s1.append(step(vars={"answer": BEST[0]}, check=f"all {N * M} start pairs tried (only non-zero shown) → {BEST[0]}", final=True, en="Done.", hi="Done."))
BEST = [0]
brow = lambda j: 0
bcol = lambda i: 0
def cell(i, j, dp):
    if S1[i - 1] == S2[j - 1]:
        v = 1 + dp[i - 1][j - 1]; BEST[0] = max(BEST[0], v)
        return v, [(i - 1, j - 1)], f"'{S1[i-1]}' == '{S2[j-1]}' → 1 + {dp[i-1][j-1]} = {v} (ans = {BEST[0]})"
    return 0, [], f"'{S1[i-1]}' ≠ '{S2[j-1]}' → 0 (run broken)"
def POST(dp):
    return BEST[0], f"answer = max over all cells = {BEST[0]}"
s3, s4, _ = tabS(S1, S2, brow, bcol, cell, post=POST)
DRY = {"brute": {"input": INP, "steps": s1}, "optimal": {"input": INP, "steps": s3}, "space": {"input": INP, "steps": s4}}
