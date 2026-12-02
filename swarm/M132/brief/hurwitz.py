"""M132 brief writer: X^j Xi_4 at single points, in any characteristic, by Hurwitz series (derivative sequences).

A Hurwitz series is the sequence a = (a^(0), a^(1), ...) of derivatives at s = 0. Products use Leibniz,
(ab)^(n) = sum_j C(n, j) a^(j) b^(n-j); inverses use a^(0) R^(n) = -sum_{j>=1} C(n, j) a^(j) R^(n-j). No division by
n!, so this works mod small primes (p = 13 with orders up to 20). The ODE x' = f(x) of M126's level-<=4 field (X64's
export, raw 9 state variables) gives x^(n+1) = (f(x))^(n); then (Xi_4(x(s)))^(n) = X^n Xi_4 at the point.

Used by census.py for the conditions beyond the symbolic ones. Self-test: python hurwitz.py --p 13 (compares with the
symbolic N_j of census.py's cache at random points and at Killing points).
"""
import json
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ('K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J')
SYM = ('hF', 'hFF', 'omF', 'lFF', 'lGG')
ZERO = ('omG', 'lFG')
INV = {'u0': 'K0', 'ub0': 'Kb0', 'q0': 'Q0', 'qb0': 'Qb0'}


class Field:
    def __init__(self, p, I):
        self.p, self.I = p, I
        data = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
        self.pol = {}
        for key, terms in data.items():
            rows = []
            for num, den, factors in terms:
                coeff = num * pow(den, -1, p) % p
                exp = [0] * 9
                cexp = [0] * 5
                dead = False
                for v, e in factors:
                    if v == 'I':
                        coeff = coeff * pow(I, e, p) % p
                    elif v in ZERO:
                        dead = True
                    elif v in INV:
                        exp[STATE.index(INV[v])] -= e
                    elif v in SYM:
                        cexp[SYM.index(v)] += e
                    else:
                        exp[STATE.index(v)] += e
                if not dead:
                    rows.append((coeff, tuple(exp), tuple(cexp)))
            self.pol[key] = rows

    def specialise(self, c):
        """numeric constants -> {key: [(coeff, exp)]}"""
        p = self.p
        out = {}
        for key, rows in self.pol.items():
            acc = {}
            for coeff, exp, cexp in rows:
                v = coeff
                for ci, e in zip(c, cexp):
                    if e:
                        v = v * pow(ci, e, p) % p
                if v:
                    acc[exp] = (acc.get(exp, 0) + v) % p
            out[key] = [(v, e) for e, v in acc.items() if v]
        return out


def hmul(a, b, p, N):
    return [sum(comb(n, j) * a[j] * b[n - j] for j in range(n + 1)) % p for n in range(N + 1)]


def hinv(a, p, N):
    r = [pow(a[0], -1, p)]
    i0 = r[0]
    for n in range(1, N + 1):
        r.append(-i0 * sum(comb(n, j) * a[j] * r[n - j] for j in range(1, n + 1)) % p)
    return r


def conditions(field, gam, bet, rho, c, N):
    """[X^n Xi_4 at the Fix point k = 1, (gam, bet, rho), constants c, for n = 0..N] mod p."""
    p, I = field.p, field.I
    pol = field.specialise(c)
    hF = c[0] % p
    x0 = [1, 1, I * gam % p, -I * gam % p, I * bet % p, -I * bet % p, rho % p, rho % p, 0]
    mi = pow(2 * I, -1, p)
    # x[i] = list of known derivatives of state i
    x = [[v] for v in x0]

    def evalpoly(rows, xs, invs, n):
        """Hurwitz series to order n of sum coeff * prod x_j^e_j (e_j may be negative for K0, Kb0, Q0, Qb0)."""
        cache = {}

        def power(j, e):
            if (j, e) in cache:
                return cache[(j, e)]
            if e == 0:
                s = [1] + [0] * n
            elif e > 0:
                s = xs[j] if e == 1 else hmul(power(j, e - 1), xs[j], p, n)
            else:
                s = invs[j] if e == -1 else hmul(power(j, e + 1), invs[j], p, n)
            cache[(j, e)] = s
            return s

        tot = [0] * (n + 1)
        for coeff, exp in rows:
            s = None
            for j, e in enumerate(exp):
                if e:
                    t = power(j, e)
                    s = t if s is None else hmul(s, t, p, n)
            if s is None:
                s = [1] + [0] * n
            for k in range(n + 1):
                tot[k] = (tot[k] + coeff * s[k]) % p
        return tot

    for n in range(N):
        xs = [xi[:n + 1] for xi in x]
        invs = {j: hinv(xs[j], p, n) for j in (0, 1, 4, 5)}
        Q2 = evalpoly(pol['Q2'], xs, invs, n)
        Qb2 = evalpoly(pol['Qb2'], xs, invs, n)
        Im3 = evalpoly(pol['ImQQ3'], xs, invs, n)
        K, Kb, g, gb, Q, Qb, Q1, Qb1, J = xs
        rhs = [
            [(g[k] - 2 * hmul(Kb, Q, p, n)[k]) % p for k in range(n + 1)],
            [(gb[k] - 2 * hmul(K, Qb, p, n)[k]) % p for k in range(n + 1)],
            [(hF * K[k] - 2 * hmul(gb, Q, p, n)[k]) % p for k in range(n + 1)],
            [(hF * Kb[k] - 2 * hmul(g, Qb, p, n)[k]) % p for k in range(n + 1)],
            Q1, Qb1, Q2, Qb2,
            [(mi * hmul(Q2, Qb1, p, n)[k] - mi * hmul(Qb2, Q1, p, n)[k] + Im3[k]) % p for k in range(n + 1)],
        ]
        for i in range(9):
            x[i].append(rhs[i][n])
    xs = [xi[:N + 1] for xi in x]
    invs = {j: hinv(xs[j], p, N) for j in (0, 1, 4, 5)}
    return evalpoly(pol['Xi'], xs, invs, N)


if __name__ == '__main__':
    import argparse, pickle, random
    from sympy import sqrt_mod
    ap = argparse.ArgumentParser()
    ap.add_argument('--p', type=int, default=13)
    ap.add_argument('--K', type=int, default=8, help='compare with census cache census_polys_p<p>_K<K>.pkl')
    args = ap.parse_args()
    p = args.p
    I = int(sqrt_mod(-1, p)); I = min(I, p - I)
    fld = Field(p, I)
    eqs, kcd = pickle.loads((Path(__file__).parent / 'scratch' / ('census_polys_p%d_K%d.pkl' % (p, args.K))).read_bytes())

    def ev(poly, pt):
        return sum(c * pt[0] ** e[0] * pt[1] ** e[1] * pt[2] ** e[2] * pt[3] ** e[3] * pt[4] ** e[4] * pt[5] ** e[5]
                   * pt[6] ** e[6] * pt[7] ** e[7] for e, c in poly.items()) % p

    rng = random.Random(1)
    bad = 0
    # 1) zero pattern and proportionality at random points: N_j(pt) = unit(gam, bet) * H_j(pt)
    ratios = {}
    for trial in range(40):
        gam, bet = rng.randrange(1, p), rng.randrange(1, p)
        for rep in range(2):
            rho = rng.randrange(p)
            c = [rng.randrange(p) for _ in range(5)]
            H = conditions(fld, gam, bet, rho, c, args.K)
            pt = (gam, bet, rho, *c)
            for j in sorted(eqs):
                a, b = ev(eqs[j], pt), H[j]
                if (a == 0) != (b == 0):
                    bad += 1
                if b:
                    r = a * pow(b, -1, p) % p
                    key = (gam, bet, j)
                    if key in ratios and ratios[key] != r:
                        bad += 1
                    ratios[key] = r
            for j in range(1, args.K + 1, 2):
                if H[j]:
                    bad += 1   # odd orders vanish on Fix
    print('random points: mismatches %d (zero pattern, unit ratio depending on (gam, bet) only, odd orders zero)' % bad)
    # 2) Killing points: all X^j Xi_4 = 0 for j >= 1 (KC1 = hF + gam^2 - 4 bet gam, KC2: rho = 4 bet^2 - 2 bet gam;
    # KC3, KC4 solved by search over the remaining constants)
    found = 0
    for trial in range(400):
        gam, bet = rng.randrange(1, p), rng.randrange(1, p)
        hF = (4 * bet * gam - gam * gam) % p
        rho = (4 * bet * bet - 2 * bet * gam) % p
        c = [hF] + [rng.randrange(p) for _ in range(4)]
        pt = (gam, bet, rho, *c)
        if all(ev(f, pt) == 0 for f in kcd):
            H = conditions(fld, gam, bet, rho, c, 20)
            found += 1
            if any(H[1:]):
                bad += 1
                print('Killing point with nonzero X^j Xi_4:', pt, H)
    print('Killing points tested: %d (orders 1..20 all zero required); total mismatches %d' % (found, bad))
    raise SystemExit(1 if bad else 0)
