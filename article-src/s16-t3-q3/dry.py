from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

N, M = 3, 3
Gd = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]

def sv(a, R):
    i, j = a
    if i < 0 or j < 0: return 0, "outside → 0"
    if Gd[i][j] == 1: return 0, "obstacle → 0"
    if i == 0 and j == 0: return 1, "start → 1"
    u = R((i - 1, j), "U"); l = R((i, j - 1), "L")
    return u + l, f"{u} + {l} = {u + l}"
V = lambda a: {"i": a[0], "j": a[1]}
s1, _ = rec(sv, (2, 2), lambda a: f'{a[0]},{a[1]}' if a[0] >= 0 and a[1] >= 0 and Gd[a[0]][a[1]] == 0 else ('X' if a[0] >= 0 and a[1] >= 0 else 'out'), "f(i, j) tree; X = obstacle", vars_fn=V, spread=0.8)
def view(c): return [board([[c.get((i, j), "·") for j in range(M)] for i in range(N)], "dp")]
s2, _ = rec(sv, (2, 2), lambda a: f'{a[0]},{a[1]}' if a[0] >= 0 and a[1] >= 0 and Gd[a[0]][a[1]] == 0 else ('X' if a[0] >= 0 and a[1] >= 0 else 'out'), "memo tree: ⚡ = from dp", memo=True, view=view, vars_fn=V, spread=0.8)

dp = [[None] * M for _ in range(N)]; s3 = []
for i in range(N):
    for j in range(M):
        if Gd[i][j]: dp[i][j] = 0; s3.append(gstep([board(Gd, "grid", hl=[(i, j)]), board(dp, "dp", hl=[(i, j)])], vars={"i": i, "j": j}, check=f"({i},{j}) obstacle → 0", en="Blocked.", hi="Band.", title=f"({i},{j}) X")); continue
        if i == 0 and j == 0: dp[0][0] = 1; s3.append(gstep([board(Gd, "grid"), board(dp, "dp", hl=[(0, 0)])], check="dp[0][0] = 1", en="Base.", hi="Base.", title="base")); continue
        u = dp[i - 1][j] if i > 0 else 0; l = dp[i][j - 1] if j > 0 else 0; dp[i][j] = u + l
        s3.append(gstep([board(Gd, "grid"), board(dp, "dp", hl=[(i, j)], ok=([(i - 1, j)] if i else []) + ([(i, j - 1)] if j else []))], vars={"i": i, "j": j, "up": u, "left": l}, check=f"dp[{i}][{j}] = {u} + {l} = {dp[i][j]}", en="Up + left.", hi="Up + left.", title=f"({i},{j})"))
s3.append(gstep([board(dp, "dp", ok=[(N - 1, M - 1)])], vars={"answer": dp[N - 1][M - 1]}, final=True, en="2.", hi="2."))

prev = [0] * M; s4 = []
for i in range(N):
    cur = [0] * M
    for j in range(M):
        cur[j] = 0 if Gd[i][j] else (1 if i == j == 0 else (prev[j] if i else 0) + (cur[j - 1] if j else 0))
    s4.append(step(arrays=[arr(Gd[i], f"grid row {i}"), arr(prev, "prev"), arr(cur, "cur", hl=list(range(M)))], vars={"i": i}, check=f"row {i}: cur = {cur}", en="Obstacle cells stay 0.", hi="Obstacle cells 0.", title=f"row {i}"))
    prev = cur
s4.append(step(arrays=[arr(prev, "prev", ok=[M - 1])], vars={"answer": prev[-1]}, final=True, en="2.", hi="2."))
DRY = {"brute": {"input": "grid = [[0,0,0],[0,1,0],[0,0,0]]", "steps": s1}, "better": {"input": "grid = [[0,0,0],[0,1,0],[0,0,0]]", "steps": s2}, "optimal": {"input": "grid = [[0,0,0],[0,1,0],[0,0,0]]", "steps": s3}, "space": {"input": "grid = [[0,0,0],[0,1,0],[0,0,0]]", "steps": s4}}
