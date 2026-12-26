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


def stbl(dp, s1, s2, fv=str, hl=(), ok=(), name="dp[i][j]"):
    """(n+1)×(m+1) table with the strings as headers; cell (i, j) -> board (i+1, j+1)."""
    rows = [["", "∅"] + list(s2)]
    for i, r in enumerate(dp):
        rows.append([("∅" if i == 0 else s1[i - 1])] + ["·" if v is None else fv(v) for v in r])
    sh = lambda cs: [(r + 1, c + 1) for r, c in cs]
    return board(rows, name, hl=sh(hl), ok=sh(ok))


def tabS(s1, s2, brow, bcol, cell, fv=str, post=None, extra=lambda: []):
    """String DP on lengths: dp[0][j] = brow(j), dp[i][0] = bcol(i); cell(i, j, dp) -> (v, deps, why)."""
    n, m = len(s1), len(s2)
    dp = [[None] * (m + 1) for _ in range(n + 1)]
    for j in range(m + 1): dp[0][j] = brow(j)
    for i in range(n + 1): dp[i][0] = bcol(i)
    base = [(0, j) for j in range(m + 1)] + [(i, 0) for i in range(n + 1)]
    s3 = [gstep(extra() + [stbl(dp, s1, s2, fv, ok=base)], check=f"base: row 0 = [{', '.join(fv(dp[0][j]) for j in range(m + 1))}], column 0 = [{', '.join(fv(dp[i][0]) for i in range(n + 1))}]", en="Empty-prefix row and column first.", hi="Pehle khaali-prefix wali row aur column.", title="base")]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            v, deps, why = cell(i, j, dp)
            dp[i][j] = v
            s3.append(gstep(extra() + [stbl(dp, s1, s2, fv, hl=[(i, j)], ok=deps)], vars={"i": i, "j": j, "s1[i-1]": s1[i - 1], "s2[j-1]": s2[j - 1]}, check=f"dp[{i}][{j}] = {why}", en="Green cells are what this cell reads.", hi="Green cells wo jo ye cell padhti.", title=f"({i},{j})"))
    a, note = post(dp) if post else (dp[n][m], f"answer = dp[{n}][{m}] = {fv(dp[n][m])}")
    s3.append(gstep([stbl(dp, s1, s2, fv, ok=[(n, m)])], vars={"answer": fv(a) if isinstance(a, bool) else a}, check=note, final=True, en="Table complete.", hi="Table poori."))
    prev = [brow(j) for j in range(m + 1)]
    hdr = ["∅"] + list(s2)
    s4 = [step(arrays=[arr(hdr, "s2"), arr([fv(x) for x in prev], "prev (row 0)")], check="prev = row 0", en="Only the previous row is kept.", hi="Sirf pichhli row.", title="base")]
    for i in range(1, n + 1):
        cur = [None] * (m + 1); cur[0] = bcol(i)
        for j in range(1, m + 1): cur[j] = cell(i, j, {i - 1: prev, i: cur})[0]
        s4.append(step(arrays=[arr(hdr, "s2"), arr([fv(x) for x in prev], f"prev (row {i - 1})"), arr([fv(x) for x in cur], f"cur (row {i}, '{s1[i - 1]}')", hl=list(range(m + 1)))], vars={"i": i}, check=f"row {i} ('{s1[i - 1]}'): cur = [{', '.join(fv(x) for x in cur)}] → prev = cur", en="dp[i−1] → prev, dp[i] → cur.", hi="dp[i−1] → prev, dp[i] → cur.", title=f"row {i}"))
        prev = cur
    fake = [None] * n + [prev]
    a, note = post(fake) if post else (prev[m], f"answer = prev[{m}] = {fv(prev[m])}")
    s4.append(step(arrays=[arr([fv(x) for x in prev], "prev", ok=[m])], vars={"answer": fv(a) if isinstance(a, bool) else a}, check=note, final=True, en="Done with O(m) memory.", hi="O(m) memory me done."))
    return s3, s4, dp


def rtbl(dp, n, states, hdr, fv=str, hl=(), ok=(), name="dp[ind][state]"):
    rows = [["ind"] + hdr] + [[str(i)] + ["·" if dp.get((i, s)) is None else fv(dp[(i, s)]) for s in states] for i in range(n + 1)]
    pos = {s: k for k, s in enumerate(states)}
    sh = lambda cs: [(i + 1, pos[s] + 1) for i, s in cs]
    return board(rows, name, hl=sh(hl), ok=sh(ok))


def tabRows(n, states, hdr, base, cell, root, fv=str, extra=lambda i: [], base_note=None):
    """Rows ind = n..0 (filled from n−1 down to 0), columns = states.
    base(ind, s) -> value or None; cell(ind, s, get) -> (v, deps[(ind2, s2)], why)."""
    dp = {}
    bs = []
    for i in range(n + 1):
        for s in states:
            b = base(i, s)
            if b is not None: dp[(i, s)] = b; bs.append((i, s))
    s3 = [gstep(extra(n) + [rtbl(dp, n, states, hdr, fv, ok=bs)], check=base_note or ("base cells: ind = n (no days left)" + (" and cap = 0" if any(i < n for i, _ in bs) else "") + " → 0"), en="Fill from the last day backwards.", hi="Aakhri din se peeche ki taraf bharo.", title="base")]
    get = lambda i, s: dp[(i, s)]
    for i in range(n - 1, -1, -1):
        for s in states:
            if (i, s) in dp: continue
            v, deps, why = cell(i, s, get)
            dp[(i, s)] = v
            s3.append(gstep(extra(i) + [rtbl(dp, n, states, hdr, fv, hl=[(i, s)], ok=deps)], vars={"ind": i, "state": hdr[states.index(s)]}, check=f"dp[{i}][{hdr[states.index(s)]}] = {why}", en="Reads only row ind+1 (or ind+2).", hi="Sirf row ind+1 (ya ind+2) padhti.", title=f"({i},{hdr[states.index(s)]})"))
    s3.append(gstep([rtbl(dp, n, states, hdr, fv, ok=[(0, root)])], vars={"answer": dp[(0, root)]}, check=f"answer = dp[0][{hdr[states.index(root)]}] = {dp[(0, root)]}", final=True, en="Table complete.", hi="Table poori."))
    # space: keep the rows ahead only
    rows = {n: {s: base(n, s) for s in states}}
    s4 = [step(arrays=[arr(hdr, "state"), arr([fv(rows[n][s]) for s in states], f"ahead (ind {n})")], check="ahead = row n (all 0)", en="Only the next row(s) are kept.", hi="Sirf agli row(s) rakhi.", title="base")]
    for i in range(n - 1, -1, -1):
        rows[i] = {}
        for s in states:
            b = base(i, s)
            rows[i][s] = b if b is not None else cell(i, s, lambda i2, s2: rows[i2][s2])[0]
        s4.append(step(arrays=[arr(hdr, "state"), arr([fv(rows[i + 1][s]) for s in states], f"ahead (ind {i + 1})"), arr([fv(rows[i][s]) for s in states], f"cur (ind {i})", hl=list(range(len(states))))], vars={"ind": i}, check=f"ind {i}: cur = [{', '.join(fv(rows[i][s]) for s in states)}] → ahead = cur", en="Same formulas, dp[ind+1] → ahead.", hi="Wahi formulas, dp[ind+1] → ahead.", title=f"ind {i}"))
    s4.append(step(arrays=[arr([fv(rows[0][s]) for s in states], "cur", ok=[states.index(root)])], vars={"answer": rows[0][root]}, check=f"answer = cur[{hdr[states.index(root)]}] = {rows[0][root]}", final=True, en="Done with O(1) rows.", hi="O(1) rows me done."))
    return s3, s4


def ibrd(dp, lo, hi, hl=(), ok=(), name="dp[i][j]", fv=str):
    """interval table: rows i, cols j in lo..hi; dp dict {(i, j): v}"""
    rows = [["i\\j"] + list(range(lo, hi + 1))]
    for i in range(lo, hi + 1):
        rows.append([str(i)] + [("" if j < i - 1 else ("·" if (i, j) not in dp else fv(dp[(i, j)]))) for j in range(lo, hi + 1)])
    sh = lambda cs: [(i - lo + 1, j - lo + 1) for i, j in cs if lo <= i <= hi and lo <= j <= hi]
    return board(rows, name, hl=sh(hl), ok=sh(ok))


def itab(lo, hi, base, cell, fv=str, name="dp[i][j]", extra=lambda: [], jfrom=lambda i: i):
    """Partition DP tabulation: i from hi down to lo, j from jfrom(i) to hi.
    base(i, j) -> value or None; cell(i, j, dp) -> (v, deps, why)."""
    dp = {}
    s = []
    for i in range(hi, lo - 1, -1):
        for j in range(jfrom(i), hi + 1):
            b = base(i, j)
            if b is not None:
                dp[(i, j)] = b; continue
            v, deps, why = cell(i, j, dp)
            dp[(i, j)] = v
            s.append(gstep(extra() + [ibrd(dp, lo, hi, hl=[(i, j)], ok=deps, name=name, fv=fv)], vars={"i": i, "j": j}, check=f"dp[{i}][{j}] = {why}", en="Smaller ranges are already filled.", hi="Chhote ranges pehle se bhare.", title=f"({i},{j})"))
    bd = {k: v for k, v in dp.items() if base(*k) is not None}
    s.insert(0, gstep(extra() + [ibrd(bd, lo, hi, ok=list(bd), name=name, fv=fv)], check="base cells filled (" + ", ".join(f"dp[{i}][{j}]={fv(v)}" for (i, j), v in list(bd.items())[:6]) + (" …" if len(bd) > 6 else "") + ")", en="i goes from right to left, j from i to the right.", hi="i right se left, j i se right.", title="base"))
    return s, dp
