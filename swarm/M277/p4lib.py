"""M277. P4 test for arbitrary axis data, exact modulo a prime.

P4 (b29712d1, X162 disk.md): Riccati + Q2 = C32 = Q3 = 0 along the axis, with one set of constants.
Rows: X162's Cartesian exporter (swarm/X162/cartesian.py, raw(top=4)):
  plateau=False  particular branch, constants b20 b11 b02 pp I2 | c30 c21 c12 c03 I4 j2
  plateau=True   constant transform (j2 = 0, c03 = 0) with the transported pairs (a,b) [m=1], (c,d) [m=2]

Facts used (asserted below on the exported polynomials):
  Q2 is affine in (b20, b02, b11, pp);
  C32, Q3 are affine in (c30, c21, c12, c03, I4, j2) once the Q2 constants are fixed.
So for given axis data (K, sigma, tau)(l), n, I2 [and pairs], P4 is the solvability of two linear
systems whose rows are the row polynomials at points of the orbit; `solve_constants` does this.

Arithmetic: integers modulo P (default 1000003); power series in h = l - l0 truncated at order M.
"""
import sys

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402

P = 1000003
LIN2 = ["b20", "b02", "b11", "pp"]
LIN3 = ["c30", "c21", "c12", "c03", "I4", "j2"]


def setprime(p):
    global P
    P = p


def inv(a):
    a %= P
    assert a, "division by zero mod P"
    return pow(a, P - 2, P)


def frac(num, den=1):
    return num % P * inv(den) % P


# ---------- truncated power series over F_P (lists, index = power of h) ----------
def sconst(c, M):
    return [c % P] + [0] * M


def sadd(a, b):
    return [(x + y) % P for x, y in zip(a, b)]


def ssub(a, b):
    return [(x - y) % P for x, y in zip(a, b)]


def sscale(c, a):
    return [c * x % P for x in a]


def smul(a, b):
    M = len(a) - 1
    out = [0] * (M + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(M + 1 - i):
                out[i + j] = (out[i + j] + x * b[j]) % P
    return out


def sinv(a):
    M = len(a) - 1
    out = [0] * (M + 1)
    i0 = inv(a[0])
    out[0] = i0
    for m in range(1, M + 1):
        s = 0
        for j in range(1, m + 1):
            s += a[j] * out[m - j]
        out[m] = (-s) * i0 % P
    return out


def sder(a):
    """d/dh; the result is exact to one order less (top coefficient set to 0)."""
    M = len(a) - 1
    return [(i + 1) * a[i + 1] % P for i in range(M)] + [0]


def cos_sin(c0, s0, w, M):
    """Series of cos(phi0 + w h), sin(phi0 + w h) given c0 = cos phi0, s0 = sin phi0."""
    cs, sn = [0] * (M + 1), [0] * (M + 1)
    term = 1
    for i in range(M + 1):
        # (w h)^i / i!
        if i % 4 == 0:
            cs[i] = term
        elif i % 4 == 1:
            sn[i] = term
        elif i % 4 == 2:
            cs[i] = -term % P
        else:
            sn[i] = -term % P
        term = term * w % P * inv(i + 1) % P
    c = ssub(sscale(c0, cs), sscale(s0, sn))
    s = sadd(sscale(s0, cs), sscale(c0, sn))
    return c, s


# ---------- axis data -> jets ----------
def axis_jets(K, sigma, tau, n, I2, order):
    """K, sigma, tau: series in h.  Returns x0, lists P_i, T_i (i <= order) at h = 0 and the Riccati defect."""
    M = len(K) - 1
    Ki = sinv(K)
    x = sscale(-n, sigma)
    L = sscale(inv(2), smul(sder(K), Ki))  # D log k
    p = sadd(L, x)
    T = sadd(ssub(tau, sconst(I2, M)), sscale(n, Ki))
    # Riccati: Dx = x^2 + n^2 (1 - K^-2) + 2 n T / K   (exact to order M-1)
    ric = ssub(sder(x), sadd(sadd(smul(x, x), sscale(n * n, ssub(sconst(1, M), smul(Ki, Ki)))),
                             sscale(2 * n, smul(T, Ki))))
    fact = 1
    Pj, Tj = [], []
    for i in range(order + 1):
        Pj.append(p[i] * fact % P)
        Tj.append(T[i] * fact % P)
        fact = fact * (i + 1) % P
    return dict(K=K[0], x=x[0], P=Pj, T=Tj, riccati=ric[:M - 1])


# ---------- rows ----------
_rows = {}


def rows(plateau):
    if plateau not in _rows:
        r = C.raw(top=4, plateau=plateau)
        out = {}
        for s in ("Q2", "C32", "Q3"):
            terms = []
            for mon, c in r[s].to_dict().items():
                cc = int(c.p) % P * inv(int(c.q)) % P
                terms.append((tuple((i, int(e)) for i, e in enumerate(mon) if e), cc))
            out[s] = terms
        _rows[plateau] = out
    return _rows[plateau]


NAMES = C.names
IDX = {s: i for i, s in enumerate(NAMES)}


def point_values(k, jets, n, consts, pairs=None):
    """Values of the exporter's variables at one axis point (k = sqrt(K) mod P must exist)."""
    v = {"k": k, "ki": inv(k), "nu": n % P, "ni": inv(n), "x": jets["x"]}
    for i, val in enumerate(jets["P"]):
        v[f"P{i}"] = val
    for i, val in enumerate(jets["T"]):
        v[f"T{i}"] = val
    v.update({s: c % P for s, c in consts.items()})
    for s in "abcd":
        v[s] = 0
    if pairs:
        v.update({s: c % P for s, c in pairs.items()})
    return v


def affine(terms, vals, unknowns):
    """Row as an affine form in `unknowns`: returns (const, {unknown: coeff}).  Asserts affinity."""
    uidx = {IDX[s]: s for s in unknowns}
    const, lin = 0, {s: 0 for s in unknowns}
    for mon, c in terms:
        acc, which = c, None
        for i, e in mon:
            if i in uidx:
                assert e == 1 and which is None, "row not affine in the chosen constants"
                which = uidx[i]
            else:
                name = NAMES[i]
                assert name in vals, f"variable {name} has no value"
                acc = acc * pow(vals[name], e, P) % P
        if which is None:
            const = (const + acc) % P
        else:
            lin[which] = (lin[which] + acc) % P
    return const, lin


def evaluate(terms, vals):
    c, _ = affine(terms, vals, [])
    return c


def solve_affine(eqs, unknowns):
    """eqs: list of (const, {u: coeff}).  Gauss mod P.
    Returns (consistent, rank, particular solution with free unknowns = 0, list of free unknowns)."""
    cols = list(unknowns)
    M = [[e[1][u] % P for u in cols] + [(-e[0]) % P] for e in eqs]
    rk, piv = 0, []
    for c in range(len(cols)):
        r = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if r is None:
            continue
        M[rk], M[r] = M[r], M[rk]
        iv = inv(M[rk][c])
        M[rk] = [a * iv % P for a in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f * b) % P for a, b in zip(M[i], M[rk])]
        piv.append(c)
        rk += 1
    consistent = all(row[-1] == 0 for row in M[rk:])
    sol = {u: 0 for u in cols}
    for r, c in enumerate(piv):
        sol[cols[c]] = M[r][-1]
    free = [cols[c] for c in range(len(cols)) if c not in piv]
    # kernel vectors (for reporting the freedom)
    kernel = []
    for fc in [c for c in range(len(cols)) if c not in piv]:
        vec = {u: 0 for u in cols}
        vec[cols[fc]] = 1
        for r, c in enumerate(piv):
            vec[cols[c]] = (-M[r][fc]) % P
        kernel.append(vec)
    return consistent, rk, sol, free, kernel


def solve_constants(samples, n, I2, plateau=False, pairs_at=None, fixed=None):
    """samples: list of (k, jets).  pairs_at: list of pair dicts per sample (plateau only).
    fixed: constants prescribed in advance (e.g. gauge c03 = 0).
    Returns dict(ok2, ok3, consts, rank2, rank3, free2, free3, kernel3)."""
    R = rows(plateau)
    fixed = dict(fixed or {})
    base = {"I2": I2 % P}
    if plateau:
        base.update(j2=0, c03=0)
    un2 = [u for u in LIN2 if u not in fixed]
    eqs = []
    for i, (k, jets) in enumerate(samples):
        vals = point_values(k, jets, n, {**base, **fixed}, pairs_at[i] if pairs_at else None)
        eqs.append(affine(R["Q2"], vals, un2))
    ok2, rk2, sol2, free2, ker2 = solve_affine(eqs, un2)
    consts = {**base, **fixed, **sol2}
    un3 = [u for u in LIN3 if u not in fixed and not (plateau and u in ("j2", "c03"))]
    eqs = []
    for i, (k, jets) in enumerate(samples):
        vals = point_values(k, jets, n, consts, pairs_at[i] if pairs_at else None)
        for s in ("C32", "Q3"):
            eqs.append(affine(R[s], vals, un3))
    ok3, rk3, sol3, free3, ker3 = solve_affine(eqs, un3)
    consts.update(sol3)
    return dict(ok2=ok2, ok3=ok3, consts=consts, rank2=rk2, rank3=rk3, free2=free2, free3=free3,
                kernel2=ker2, kernel3=ker3)


def residuals(samples, n, consts, plateau=False, pairs_at=None):
    R = rows(plateau)
    out = []
    for i, (k, jets) in enumerate(samples):
        vals = point_values(k, jets, n, consts, pairs_at[i] if pairs_at else None)
        out.append(tuple(evaluate(R[s], vals) for s in ("Q2", "C32", "Q3")))
    return out
