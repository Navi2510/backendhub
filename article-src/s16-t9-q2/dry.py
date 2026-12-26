from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

A = [[0, 1, 1, 1], [1, 1, 1, 1], [0, 1, 1, 1]]; n, m = 3, 4
dp = [[None] * m for _ in range(n)]; cnt = 0; s2 = []
for i in range(n):
    for j in range(m):
        if i == 0 or j == 0 or A[i][j] == 0:
            dp[i][j] = A[i][j]; why = f"edge or 0 → {A[i][j]}"; deps = []
        else:
            dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]); deps = [(i - 1, j), (i, j - 1), (i - 1, j - 1)]
            why = f"1 + min({dp[i-1][j]}, {dp[i][j-1]}, {dp[i-1][j-1]}) = {dp[i][j]}"
        cnt += dp[i][j]
        s2.append(gstep([board(A, "matrix", hl=[(i, j)]), board([[("·" if v is None else v) for v in r] for r in dp], "dp", hl=[(i, j)], ok=deps)], vars={"i": i, "j": j, "count": cnt}, check=f"dp[{i}][{j}] = {why}; count += {dp[i][j]} → {cnt}", en="Green = the three neighbours.", hi="Green = teen padosi.", title=f"({i},{j})"))
s2.append(step(vars={"answer": cnt}, check=f"answer = sum of dp = {cnt}", final=True, en="Done.", hi="Done."))
s1 = []; c = 0
for i in range(n):
    for j in range(m):
        k = 0
        while i + k < n and j + k < m and all(A[r][cc] for r in range(i, i + k + 1) for cc in range(j, j + k + 1)): k += 1
        c += k
        if k: s1.append(gstep([board(A, "matrix", ok=[(r, cc) for r in range(i, i + k) for cc in range(j, j + k)])], vars={"top-left": f"({i},{j})", "squares": k, "count": c}, check=f"from ({i},{j}): sizes 1..{k} work → +{k} = {c}", en="Grow until a 0 appears.", hi="0 aane tak badhao.", title=f"({i},{j})"))
s1.append(step(vars={"answer": c}, check=f"answer = {c}", final=True, en="Done.", hi="Done."))
DRY = {"brute": {"input": "matrix = [[0, 1, 1, 1], [1, 1, 1, 1], [0, 1, 1, 1]]", "steps": s1}, "optimal": {"input": "matrix = [[0, 1, 1, 1], [1, 1, 1, 1], [0, 1, 1, 1]]", "steps": s2}}
