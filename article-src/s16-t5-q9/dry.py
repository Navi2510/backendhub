from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
from dpkit import tabS, stbl
POST = None
SPREAD = 1.0
FV = str
S1, S2 = 'cat', 'cut'; N, M = 3, 3
SPREAD = 0.8
INP = 'word1 = "cat", word2 = "cut"'

NAME = "f(i, j) tree: ↖ = same / replace, ← = insert, ↑ = delete"
def sv(a, R):
    i, j = a
    if i == 0: return j, f"s1 empty → {j} inserts"
    if j == 0: return i, f"s2 empty → {i} deletes"
    if S1[i - 1] == S2[j - 1]:
        v = R((i - 1, j - 1), "↖")
        return v, f"'{S1[i-1]}' == '{S2[j-1]}' → f({i-1},{j-1}) = {v}"
    a1 = R((i, j - 1), "ins"); a2 = R((i - 1, j), "del"); a3 = R((i - 1, j - 1), "rep")
    return 1 + min(a1, a2, a3), f"1 + min(ins {a1}, del {a2}, rep {a3}) = {1 + min(a1, a2, a3)}"
brow = lambda j: j
bcol = lambda i: i
def cell(i, j, dp):
    if S1[i - 1] == S2[j - 1]:
        return dp[i - 1][j - 1], [(i - 1, j - 1)], f"'{S1[i-1]}' == '{S2[j-1]}' → diagonal {dp[i-1][j-1]}"
    a1, a2, a3 = dp[i][j - 1], dp[i - 1][j], dp[i - 1][j - 1]
    return 1 + min(a1, a2, a3), [(i, j - 1), (i - 1, j), (i - 1, j - 1)], f"1 + min(ins {a1}, del {a2}, rep {a3}) = {1 + min(a1, a2, a3)}"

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
