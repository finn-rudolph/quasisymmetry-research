"""M136 brief writer, first test: the level-5 W-equation as a filter at a point of Fix (mod p).

Along the X-orbit through a state (M132's hz.py: Hurwitz derivative sequences of the level-<=4 field, X64 export),
the two mixed level-5 W rows L5_W12, L5_W21 of X73's export (swarm/X73/brief/res_L45.json; graph c0286807) are
evaluated as Hurwitz series. They are linear in the four cubic constants m = (mFFF, mFFG, mFGG, mGGG). Level 5's
W-equation along the orbit holds iff the linear system {coefficient n of row r = 0, n <= N} in m is consistent
(X73 Lemma 1 and the compatibility lemma; graph d5aef20e). Symmetric version: mFFG = mGGG = 0.

Also L4_W11 (must vanish identically along every X-orbit: a sanity check of the evaluator).
"""
import json, sys
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'swarm/M132/lane'))
import hz  # noqa: E402

MS = ('mFFF', 'mFFG', 'mFGG', 'mGGG')
SYMC = ('hF', 'hFF', 'omF', 'lFF', 'lGG')
ZEROC = ('omG', 'lFG')


def load_rows(names=('L4_W11', 'L5_W12', 'L5_W21')):
    d = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())
    return {k: d[k] for k in names}


class Rows:
    """rows specialised to constants c (5 symmetric) mod p: {row: {mkey: [(coef, ((atom, exp), ...))]}}"""

    def __init__(self, raw, c, p, I):
        self.p = p
        self.rows = {}
        for name, terms in raw.items():
            out = {}
            for num, den, mon in terms:
                co = num * pow(den, -1, p) % p
                atoms = []
                mkey = None
                dead = False
                for v, e in mon:
                    if v == 'I':
                        co = co * pow(I, e, p) % p
                    elif v in ZEROC:
                        dead = True
                    elif v in SYMC:
                        co = co * pow(c[SYMC.index(v)], e, p) % p
                    elif v in MS:
                        assert e == 1 and mkey is None
                        mkey = v
                    else:
                        atoms.append((v, e))
                if dead or co == 0:
                    continue
                out.setdefault(mkey, []).append((co, tuple(sorted(atoms))))
            self.rows[name] = out


def atom_series(A, N):
    """Hurwitz sequences of the export's jet atoms, length N + 1, from hz's state sequences A."""
    s = {'K0': A[0], 'Kb0': A[1], 'g0': A[2], 'gb0': A[3], 'u0': A[9], 'ub0': A[10]}
    for j in range(8):
        s['Q%d' % j] = A[4][j:j + N + 1]
        s['Qb%d' % j] = A[5][j:j + N + 1]
    for k, v in list(s.items()):
        assert len(v) >= N + 1, (k, len(v))
        s[k] = v[:N + 1]
    return s


def hmul(f, g, p, N, C):
    return [sum(C[n][j] * f[j] * g[n - j] for j in range(n + 1)) % p for n in range(N + 1)]


def row_series(rows, A, p, N):
    """-> {row: {mkey: [coefficient n = 0..N]}}"""
    C = [[comb(n, j) % p for j in range(n + 1)] for n in range(N + 1)]
    at = atom_series(A, N)
    memo = {(): [1] + [0] * N}

    def mono(atoms):
        if atoms in memo:
            return memo[atoms]
        (v, e), rest = atoms[0], atoms[1:]
        if e > 1:
            prev = mono(((v, e - 1),) + rest)
        else:
            prev = mono(rest)
        r = hmul(prev, at[v], p, N, C)
        memo[atoms] = r
        return r

    out = {}
    for name, parts in rows.rows.items():
        o = {}
        for mkey, terms in parts.items():
            acc = [0] * (N + 1)
            for co, atoms in terms:
                s = mono(atoms)
                for n in range(N + 1):
                    acc[n] = (acc[n] + co * s[n]) % p
            o[mkey] = acc
        out[name] = o
    return out


def rank_mod(M, p):
    M = [r[:] for r in M]
    rk, col = 0, 0
    ncol = len(M[0]) if M else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][col] % p), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][col], -1, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col]:
                f = M[i][col]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def consistency(rs, p, N, ms=MS, rows=('L5_W12', 'L5_W21')):
    """per truncation n = 0..N: (rank, augmented rank) of {coefficient k <= n of the rows} in the unknowns ms"""
    res = []
    for n in range(N + 1):
        B = []
        for r in rows:
            for k in range(n + 1):
                B.append([rs[r].get(m, [0] * (N + 1))[k] for m in ms] + [rs[r].get(None, [0] * (N + 1))[k]])
        rk = rank_mod([b[:-1] for b in B], p)
        ra = rank_mod(B, p)
        res.append((rk, ra))
    return res


def run_point(state, c, p, I, N, raw=None, model=None):
    model = model or hz.Model()
    raw = raw or load_rows()
    _, A = model.run(state, c, N + 7, p, I)
    rows = Rows(raw, c, p, I)
    rs = row_series(rows, A, p, N)
    return rs, A
