from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
from dpkit import tabS, stbl
POST = None
SPREAD = 1.0
FV = str
S1, S2 = 'sea', 'eat'; N, M = 3, 3
INP = 'word1 = "sea", word2 = "eat"'
def POST(dp):
    l = dp[N][M]
    return N + M - 2 * l, f'LCS = {l} → {N} + {M} − 2·{l} = {N + M - 2 * l}'

NAME = "f(i, j) tree: i, j = prefix lengths; edge ↖ = match, ↑ = drop s1 char, ← = drop s2 char"
def sv(a, R):
    i, j = a
    if i == 0 or j == 0: return 0, "empty prefix → 0"
    if S1[i - 1] == S2[j - 1]:
        v = 1 + R((i - 1, j - 1), "↖")
        return v, f"'{S1[i-1]}' == '{S2[j-1]}' → 1 + f({i-1},{j-1}) = {v}"
    u = R((i - 1, j), "↑"); l = R((i, j - 1), "←")
    return max(u, l), f"'{S1[i-1]}' ≠ '{S2[j-1]}' → max({u}, {l}) = {max(u, l)}"
brow = lambda j: 0
bcol = lambda i: 0
def cell(i, j, dp):
    if S1[i - 1] == S2[j - 1]:
        v = 1 + dp[i - 1][j - 1]
        return v, [(i - 1, j - 1)], f"'{S1[i-1]}' == '{S2[j-1]}' → 1 + dp[{i-1}][{j-1}] = {v}"
    v = max(dp[i - 1][j], dp[i][j - 1])
    return v, [(i - 1, j), (i, j - 1)], f"'{S1[i-1]}' ≠ '{S2[j-1]}' → max(up {dp[i-1][j]}, left {dp[i][j-1]}) = {v}"

V = lambda a: {"i": a[0], "j": a[1]}
LAB = globals().get("LAB", lambda a, v: "=" + FV(v))
def view(c):
    return [stbl([[c.get((i, j)) for j in range(M + 1)] for i in range(N + 1)], S1, S2, FV, name="dp (memo)")]
s1, _ = rec(sv, (N, M), lambda a: f"{a[0]},{a[1]}", NAME, vars_fn=V, lab_fn=LAB, spread=SPREAD)
s2, _ = rec(sv, (N, M), lambda a: f"{a[0]},{a[1]}", "memo tree: ⚡ = answer already in dp", memo=True, view=view, vars_fn=V, lab_fn=LAB, spread=SPREAD)
if POST:
    for ss in (s1, s2):
        a, note = POST({N: {M: ss[-1]["vars"]["answer"]}})
        ss[-1]["vars"] = {"answer": a}; ss[-1]["check"] = note
s3, s4, _ = tabS(S1, S2, brow, bcol, cell, fv=FV, post=POST)
DRY = {"brute": {"input": INP, "steps": s1}, "better": {"input": INP, "steps": s2}, "optimal": {"input": INP, "steps": s3}, "space": {"input": INP, "steps": s4}}
