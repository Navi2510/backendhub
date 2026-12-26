from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

N, M = 2, 3
Gd = [[1, 3, 1], [1, 5, 1]]

def sv(a, R):
    i, j = a
    if i == 0 and j == 0: return Gd[0][0], f"start → {Gd[0][0]}"
    if i < 0 or j < 0: return 10**9, "outside → ∞"
    u = R((i - 1, j), "U"); l = R((i, j - 1), "L")
    v = Gd[i][j] + min(u, l)
    show = lambda x: "∞" if x >= 10**9 else x
    return v, f"{Gd[i][j]} + min({show(u)}, {show(l)}) = {v}"
V = lambda a: {"i": a[0], "j": a[1]}
s1, _ = rec(sv, (1, 2), lambda a: f'{a[0]},{a[1]}' if a[0] >= 0 and a[1] >= 0 else 'out', "f(i, j) tree: label = min sum", vars_fn=V, spread=0.8)
def view(c): return [board([[c.get((i, j), "·") for j in range(M)] for i in range(N)], "dp")]
s2, _ = rec(sv, (1, 2), lambda a: f'{a[0]},{a[1]}' if a[0] >= 0 and a[1] >= 0 else 'out', "memo tree: ⚡ = from dp", memo=True, view=view, vars_fn=V, spread=0.8)

dp = [[None] * M for _ in range(N)]; s3 = []
for i in range(N):
    for j in range(M):
        if i == 0 and j == 0: dp[0][0] = Gd[0][0]; s3.append(gstep([board(Gd, "grid", hl=[(0, 0)]), board(dp, "dp", hl=[(0, 0)])], check=f"dp[0][0] = {Gd[0][0]}", en="Base.", hi="Base.", title="base")); continue
        u = Gd[i][j] + dp[i - 1][j] if i > 0 else None; l = Gd[i][j] + dp[i][j - 1] if j > 0 else None
        dp[i][j] = min(x for x in (u, l) if x is not None)
        s3.append(gstep([board(Gd, "grid", hl=[(i, j)]), board(dp, "dp", hl=[(i, j)], ok=([(i - 1, j)] if i else []) + ([(i, j - 1)] if j else []))], vars={"i": i, "j": j, "up": "∞" if u is None else u, "left": "∞" if l is None else l}, check=f"dp[{i}][{j}] = min(up, left) = {dp[i][j]}", en="Cheaper of the two.", hi="Dono me sasta.", title=f"({i},{j})"))
s3.append(gstep([board(dp, "dp", ok=[(N - 1, M - 1)])], vars={"answer": dp[N - 1][M - 1]}, final=True, en="6.", hi="6."))

prev = [0] * M; s4 = []
for i in range(N):
    cur = [0] * M
    for j in range(M):
        if i == j == 0: cur[j] = Gd[0][0]; continue
        u = Gd[i][j] + prev[j] if i else 10**9; l = Gd[i][j] + cur[j - 1] if j else 10**9; cur[j] = min(u, l)
    s4.append(step(arrays=[arr(Gd[i], f"grid row {i}"), arr(prev, "prev"), arr(cur, "cur", hl=list(range(M)))], vars={"i": i}, check=f"row {i}: cur = {cur}", en="One row.", hi="Ek row.", title=f"row {i}"))
    prev = cur
s4.append(step(arrays=[arr(prev, "prev", ok=[M - 1])], vars={"answer": prev[-1]}, final=True, en="6.", hi="6."))
DRY = {"brute": {"input": "grid = [[1,3,1],[1,5,1]]", "steps": s1}, "better": {"input": "grid = [[1,3,1],[1,5,1]]", "steps": s2}, "optimal": {"input": "grid = [[1,3,1],[1,5,1]]", "steps": s3}, "space": {"input": "grid = [[1,3,1],[1,5,1]]", "steps": s4}}
