"""2-index DP (index i, target/capacity t) tabulation + space-optimisation dry runs.
cell(i, t, dp) -> (value, deps[(r, c)], why)   reads dp[r][c] for r in {i-1, i}
base(t) -> value for row 0."""
from rectree import board
from dryhelp import arr, step, gstep


def _tbl(dp, fv, col, hl=(), ok=()):
    W = len(dp[0])
    rows = [[col + "→"] + list(range(W))] + [[f"i={i}"] + ["·" if v is None else fv(v) for v in r] for i, r in enumerate(dp)]
    sh = lambda cs: [(r + 1, c + 1) for r, c in cs]
    return board(rows, "dp[i][" + col + "]", hl=sh(hl), ok=sh(ok))


def tab2(n, W, base, cell, fv=str, col="t", extra=lambda i: [], post=None, base_note=None):
    dp = [[None] * (W + 1) for _ in range(n)]
    for t in range(W + 1): dp[0][t] = base(t)
    s3 = [gstep(extra(0) + [_tbl(dp, fv, col, ok=[(0, t) for t in range(W + 1)])], check=base_note or ("row 0 (only item 0): " + ", ".join(f"{col}={t}→{fv(dp[0][t])}" for t in range(W + 1))), en="Base row from the base case.", hi="Base case se base row.", title="base")]
    for i in range(1, n):
        for t in range(W + 1):
            v, deps, why = cell(i, t, dp)
            dp[i][t] = v
            s3.append(gstep(extra(i) + [_tbl(dp, fv, col, hl=[(i, t)], ok=deps)], vars={"i": i, col: t}, check=f"dp[{i}][{t}] = {why}", en="Green cells are what this cell reads.", hi="Green cells wo hain jo ye cell padhti.", title=f"({i},{t})"))
    if post:
        a, note = post(dp[n - 1])
    else:
        a, note = dp[n - 1][W], f"answer = dp[{n - 1}][{W}] = {fv(dp[n - 1][W])}"
    s3.append(gstep([_tbl(dp, fv, col, ok=[(n - 1, W)] if not post else [(n - 1, t) for t in range(W + 1)])], vars={"answer": fv(a) if isinstance(a, bool) else a}, check=note, final=True, en="Table complete.", hi="Table poori."))
    # space optimisation: only prev + cur
    prev = [base(t) for t in range(W + 1)]
    s4 = [step(arrays=[arr([fv(x) for x in prev], "prev (row 0)")], check="prev = base row", en="Only the previous row is kept.", hi="Sirf pichhli row rakhi.", title="base")]
    for i in range(1, n):
        cur = [None] * (W + 1)
        for t in range(W + 1):
            cur[t] = cell(i, t, {i - 1: prev, i: cur})[0]
        s4.append(step(arrays=[arr([fv(x) for x in prev], f"prev (row {i - 1})"), arr([fv(x) for x in cur], f"cur (row {i})", hl=list(range(W + 1)))], vars={"i": i}, check=f"row {i}: cur = [{', '.join(fv(x) for x in cur)}] → prev = cur", en="Same formula, dp[i−1] → prev, dp[i] → cur.", hi="Wahi formula, dp[i−1] → prev, dp[i] → cur.", title=f"row {i}"))
        prev = cur
    if post:
        a, note = post(prev)
    else:
        a, note = prev[W], f"answer = prev[{W}] = {fv(prev[W])}"
    s4.append(step(arrays=[arr([fv(x) for x in prev], "prev", ok=[W] if not post else list(range(W + 1)))], vars={"answer": fv(a) if isinstance(a, bool) else a}, check=note, final=True, en="Done with O(target) memory.", hi="O(target) memory me done."))
    return s3, s4
