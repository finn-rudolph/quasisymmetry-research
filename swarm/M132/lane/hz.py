"""M132: fast online Hurwitz-series evaluator of X^j Xi_4 (the level-<=4 field of M126, X64 export r4_exact.json).

Same mathematics as brief/hurwitz.py (derivative sequences, no factorials, valid mod any modulus with 2 and the
initial K, Kb, Q, Qb invertible), but online: every coefficient of every monomial node is computed once, O(N^2) per
node instead of O(N^3). Works at any modulus M (13^e for p-adic lifting) and at any initial state (not only Fix).

Symmetric constants c = (hF, hFF, omF, lFF, lGG); omG = lFG = 0.
State order: K0, Kb0, g0, gb0, Q0, Qb0, Q1, Qb1, J.
"""
import json
from fractions import Fraction
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ('K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J')
INV = {'u0': 9, 'ub0': 10, 'q0': 11, 'qb0': 12}        # atoms 9..12 = 1/K0, 1/Kb0, 1/Q0, 1/Qb0
INVBASE = {9: 0, 10: 1, 11: 4, 12: 5}
SYM = ('hF', 'hFF', 'omF', 'lFF', 'lGG')
ZERO = ('omG', 'lFG')
NA = 13


def _parse(terms):
    """-> {mono(13): {cexp(5): (re Fraction, im Fraction)}}"""
    out = {}
    for num, den, factors in terms:
        coef = (Fraction(num, den), Fraction(0))
        exp = [0] * NA
        cexp = [0] * 5
        dead = False
        for v, e in factors:
            if v == 'I':
                for _ in range(e % 4):
                    coef = (-coef[1], coef[0])
            elif v in ZERO:
                dead = True
            elif v in INV:
                exp[INV[v]] += e
            elif v in SYM:
                cexp[SYM.index(v)] += e
            else:
                exp[STATE.index(v)] += e
        if dead:
            continue
        d = out.setdefault(tuple(exp), {})
        a = d.get(tuple(cexp), (Fraction(0), Fraction(0)))
        d[tuple(cexp)] = (a[0] + coef[0], a[1] + coef[1])
    return out


def _add(P, Q, scale=(Fraction(1), Fraction(0))):
    for m, d in Q.items():
        D = P.setdefault(m, {})
        for ce, (a, b) in d.items():
            sa, sb = scale
            re, im = a * sa - b * sb, a * sb + b * sa
            x = D.get(ce, (Fraction(0), Fraction(0)))
            D[ce] = (x[0] + re, x[1] + im)


def _mulatom(P, atom):
    out = {}
    for m, d in P.items():
        mm = list(m)
        mm[atom] += 1
        out[tuple(mm)] = d
    return out


def _mono(atom, coef=1, cexp=(0, 0, 0, 0, 0), extra=None):
    e = [0] * NA
    e[atom] += 1
    if extra is not None:
        e[extra] += 1
    return {tuple(e): {tuple(cexp): (Fraction(coef), Fraction(0))}}


class Model:
    def __init__(self):
        data = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
        Q2, Qb2, Im3, Xi = (_parse(data[k]) for k in ('Q2', 'Qb2', 'ImQQ3', 'Xi'))
        K0, Kb0, g0, gb0, Q0, Qb0, Q1, Qb1, J = range(9)
        rhs = []
        r = {}; _add(r, _mono(g0)); _add(r, _mono(Kb0, -2, extra=Q0)); rhs.append(r)
        r = {}; _add(r, _mono(gb0)); _add(r, _mono(K0, -2, extra=Qb0)); rhs.append(r)
        r = {}; _add(r, _mono(K0, 1, (1, 0, 0, 0, 0))); _add(r, _mono(gb0, -2, extra=Q0)); rhs.append(r)
        r = {}; _add(r, _mono(Kb0, 1, (1, 0, 0, 0, 0))); _add(r, _mono(g0, -2, extra=Qb0)); rhs.append(r)
        rhs.append(_mono(Q1))
        rhs.append(_mono(Qb1))
        rhs.append(Q2)
        rhs.append(Qb2)
        # J' = (Q2 Qb1 - Qb2 Q1)/(2i) + ImQQ3 ; 1/(2i) = -i/2
        r = {}
        _add(r, _mulatom(Q2, Qb1), (Fraction(0), Fraction(-1, 2)))
        _add(r, _mulatom(Qb2, Q1), (Fraction(0), Fraction(1, 2)))
        _add(r, Im3)
        rhs.append(r)
        self.polys = rhs + [Xi]          # 0..8 rhs, 9 = Xi
        # monomial DAG
        monos = set()
        for P in self.polys:
            monos.update(P.keys())
        nodes = {}
        order = []

        def node(m):
            if m in nodes:
                return nodes[m]
            if sum(m) == 0:
                nodes[m] = ('one',)
                return nodes[m]
            a = next(i for i, e in enumerate(m) if e)
            par = list(m); par[a] -= 1; par = tuple(par)
            node(par)
            nodes[m] = (par, a)
            order.append(m)
            return nodes[m]

        for m in sorted(monos, key=sum):
            node(m)
        self.order = order
        self.index = {m: i for i, m in enumerate(order)}
        self.one = tuple([0] * NA)

    def specialise(self, c, M, I):
        """numeric constants mod M, I = sqrt(-1) mod M -> list of [(node index or -1, coeff)] per poly"""
        out = []
        for P in self.polys:
            rows = []
            for m, d in P.items():
                v = 0
                for ce, (a, b) in d.items():
                    w = 1
                    for ci, e in zip(c, ce):
                        if e:
                            w = w * pow(ci, e, M) % M
                    num = (a.numerator * pow(a.denominator, -1, M) + I * b.numerator * pow(b.denominator, -1, M)) % M
                    v = (v + num * w) % M
                if v:
                    rows.append((self.index[m] if m != self.one else -1, v))
            out.append(rows)
        return out

    def run(self, x0, c, N, M, I, spec=None):
        """Hurwitz derivatives of Xi_4 along the orbit through state x0 (9 values) at constants c: [X^n Xi_4, n=0..N]
        mod M. Also returns the state derivative sequences."""
        if spec is None:
            spec = self.specialise(c, M, I)
        A = [[v % M] for v in x0] + [[] for _ in range(4)]
        nodes = [(self.index[par] if par != self.one else -1, a) for (par, a) in
                 (self._parent(m) for m in self.order)]
        S = [[] for _ in nodes]
        xi = []
        binom = []
        for n in range(N + 1):
            Cn = [comb(n, j) % M for j in range(n + 1)]
            # inverses
            for a, b in INVBASE.items():
                base = A[b]
                if n == 0:
                    A[a].append(pow(base[0], -1, M))
                else:
                    r = A[a]
                    s = sum(Cn[j] * base[j] * r[n - j] for j in range(1, n + 1))
                    r.append((-r[0] * s) % M)
            for k, (pi, a) in enumerate(nodes):
                Aa = A[a]
                if pi < 0:
                    S[k].append(Aa[n])
                else:
                    P = S[pi]
                    S[k].append(sum(Cn[j] * P[j] * Aa[n - j] for j in range(n + 1)) % M)
            vals = []
            for rows in spec:
                t = 0
                for idx, v in rows:
                    t += v * (S[idx][n] if idx >= 0 else (1 if n == 0 else 0))
                vals.append(t % M)
            xi.append(vals[9])
            if n < N:
                for i in range(9):
                    A[i].append(vals[i])
        return xi, A

    def _parent(self, m):
        a = next(i for i, e in enumerate(m) if e)
        par = list(m); par[a] -= 1
        return tuple(par), a


def sqrt_m1(p, e, I0):
    """sqrt(-1) mod p^e lifting I0 mod p"""
    r, q = I0, p
    M = p ** e
    while q < M:
        q = min(q * q, M)
        r = (r - (r * r + 1) * pow(2 * r, -1, q)) % q
    return r % M


def fix_state(gam, bet, rho, I, M, k=1):
    return [k % M, k % M, I * gam % M, -I * gam % M, I * bet % M, -I * bet % M, rho % M, rho % M, 0]


if __name__ == '__main__':
    import sys, time, random
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'brief'))
    import hurwitz
    p = 13
    mdl = Model()
    print('nodes', len(mdl.order))
    fld = hurwitz.Field(p, 5)
    rng = random.Random(3)
    bad = 0
    for t in range(20):
        g, b, rho = rng.randrange(1, p), rng.randrange(1, p), rng.randrange(p)
        c = [rng.randrange(p) for _ in range(5)]
        H = hurwitz.conditions(fld, g, b, rho, c, 14)
        xi, _ = mdl.run(fix_state(g, b, rho, 5, p), c, 14, p, 5)
        bad += (H != xi)
    pt = (4, 4, 9, 2, 2, 6, 1, 8)
    xi, _ = mdl.run(fix_state(*pt[:3], 5, p), pt[3:], 30, p, 5)
    print('candidate mod 13, orders 0..30:', xi)
    M = 13 ** 300
    I = sqrt_m1(13, 300, 5)
    t0 = time.time()
    xi, _ = mdl.run(fix_state(*pt[:3], I, M), pt[3:], 16, M, I)
    print('time order 16 mod 13^300: %.2fs' % (time.time() - t0))
    print('mismatches vs brief/hurwitz.py:', bad)
