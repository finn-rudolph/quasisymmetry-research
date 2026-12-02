"""M132: the helical-axis ansatz for the GENERAL (R4) (omG, lFG kept symbolic; helical_flint.py has omG = lFG = 0).

Ansatz (from the candidate's orbit, orbit_ideal.py): K = e^{i w s} (|K| = 1, helical axis); by U(1) covariance the state
at K = 1 is
   g = u = x + i y,  gb = x - i y,  Q = q = (u - i w)/2,  Qb = qb = (x - i y + i w)/2   [K' = g - 2 Kb Q = i w K]
   Q1 = q1 = i w u + w^2 + (C - x^2)/2,  Qb1 = qb1 = -i w (x - i y) + w^2 + (C - x^2)/2,  C = hF - y^2 + 2 w y,
x' = C - x^2 (the level-2 equations then hold identically), J = j(x) determined by level 3 (Q2 = i J/Qb + R).
Identities in x (numerators, all coefficients must vanish):
   L3b: Qb2(state) - [-2 i w qb1 + (-i w - x)(C - x^2)]
   L4 : J'(state) - j'(x)(C - x^2)
   XI : d/dx Xi_4(state)
Complex polynomials are pairs (re, im) of fmpq_mpoly in (x, w, y, hF, hFF, omF, lFF, lGG); a rational function is
(num, A, B) = num / (q^A qb^B).
Writes helical_system.json: the real and imaginary parts of every x-coefficient of the three numerators, as strings.
Also j(x) and Xi_4 on the ansatz.
"""
import json, sys, time
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
t0 = time.time()
VARS = ('x', 'w', 'y', 'hF', 'hFF', 'omF', 'lFF', 'lGG', 'omG', 'lFG')
R = fmpq_mpoly_ctx.get(VARS, 'lex')
x, w, y, hF, hFF, omF, lFF, lGG, omG, lFG = R.gens()
Z = R.constant(0)
ONE = R.constant(1)


class Cx:
    __slots__ = ('re', 'im')

    def __init__(self, re, im=None):
        self.re = re
        self.im = im if im is not None else Z

    def __add__(a, b):
        return Cx(a.re + b.re, a.im + b.im)

    def __sub__(a, b):
        return Cx(a.re - b.re, a.im - b.im)

    def __mul__(a, b):
        if isinstance(b, Cx):
            return Cx(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re)
        return Cx(a.re * b, a.im * b)

    def __neg__(a):
        return Cx(-a.re, -a.im)

    def diff(a, k):
        return Cx(a.re.derivative(k), a.im.derivative(k))

    def iszero(a):
        return a.re == 0 and a.im == 0


I = Cx(Z, ONE)
C1 = Cx(ONE)
half = fmpq(1, 2)
C = hF - y * y + 2 * w * y
u = Cx(x, y)
ub = Cx(x, -y)
q = (u - I * Cx(w)) * half
qb = (ub + I * Cx(w)) * half
q1 = I * Cx(w) * u + Cx(w * w + (C - x * x) * half)
qb1 = -(I * Cx(w) * ub) + Cx(w * w + (C - x * x) * half)
xd = C - x * x


def cpow(a, k):
    r = C1
    for _ in range(k):
        r = r * a
    return r


class Rat:
    """num / (q^A qb^B)"""
    __slots__ = ('n', 'A', 'B')

    def __init__(self, n, A=0, B=0):
        self.n, self.A, self.B = n, A, B

    def lift(self, A, B):
        return self.n * cpow(q, A - self.A) * cpow(qb, B - self.B)

    def __add__(a, b):
        A, B = max(a.A, b.A), max(a.B, b.B)
        return Rat(a.lift(A, B) + b.lift(A, B), A, B)

    def __sub__(a, b):
        A, B = max(a.A, b.A), max(a.B, b.B)
        return Rat(a.lift(A, B) - b.lift(A, B), A, B)

    def __mul__(a, b):
        if isinstance(b, Rat):
            return Rat(a.n * b.n, a.A + b.A, a.B + b.B)
        return Rat(a.n * b, a.A, a.B)

    def dx(a):
        # d/dx (n q^-A qb^-B) = (n' q qb - A n qb/2 - B n q/2) / (q^(A+1) qb^(B+1))
        n = a.n
        return Rat(n.diff(0) * q * qb - n * qb * fmpq(a.A, 2) - n * q * fmpq(a.B, 2), a.A + 1, a.B + 1)


data = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
CONST = {'hF': hF, 'hFF': hFF, 'omF': omF, 'lFF': lFF, 'lGG': lGG, 'omG': omG, 'lFG': lFG}
STATEV = {'g0': u, 'gb0': ub, 'Q0': q, 'Qb0': qb, 'Q1': q1, 'Qb1': qb1}


def build(key):
    """-> {power of J: Rat}"""
    out = {}
    for num, den, factors in data[key]:
        coef = Cx(R.constant(fmpq(num, den)))
        A = B = kJ = 0
        dead = False
        for v, e in factors:
            if v == 'I':
                coef = coef * cpow(I, e)
            elif v in ('K0', 'Kb0', 'u0', 'ub0'):
                pass
            elif v == 'q0':
                A += e
            elif v == 'qb0':
                B += e
            elif v == 'J':
                kJ += e
            elif v in CONST:
                coef = coef * (CONST[v] ** e)
            else:
                coef = coef * cpow(STATEV[v], e)
        if dead:
            continue
        r = Rat(coef, A, B)
        out[kJ] = out[kJ] + r if kJ in out else r
    return out


Q2, Qb2, Im3, Xi = (build(k) for k in ('Q2', 'Qb2', 'ImQQ3', 'Xi'))
print('built; J-degrees Q2 %s Qb2 %s Im3 %s Xi %s (%.1fs)' % (sorted(Q2), sorted(Qb2), sorted(Im3), sorted(Xi),
                                                             time.time() - t0), flush=True)
# L3: Q2 = Q2[1] j + Q2[0];  j = (T3 - Q2[0]) / Q2[1];  Q2[1] = i/qb expected
assert sorted(Q2) == [0, 1]
a1 = Q2[1]
assert a1.A == 0 and a1.B == 1 and (a1.n - I).iszero(), 'unexpected J-coefficient in Q2'
T3 = Rat(Cx(Z, w) * q1 * 2 + (Cx(-x, w)) * xd)        # 2 i w q1 + (i w - x)(C - x^2)
# j = (T3 - Q2[0]) * qb / i = -i qb (T3 - Q2[0])
jr = (T3 - Q2[0]) * (-(I * qb))
print('j(x): denominator q^%d qb^%d (%.1fs)' % (jr.A, jr.B, time.time() - t0), flush=True)


def subj(P):
    tot = None
    jp = Rat(C1)
    for k in range(max(P) + 1):
        if k in P:
            t = P[k] * jp
            tot = t if tot is None else tot + t
        jp = jp * jr
    return tot


T3b = Rat(Cx(Z, -w) * qb1 * 2 + (Cx(-x, -w)) * xd)
E = {}
E['L3b'] = subj(Qb2) - T3b
# J' = (Q2 Qb1 - Qb2 Q1)/(2i) + ImQQ3 ;  1/(2i) = -i/2
Q2j, Qb2j = subj(Q2), subj(Qb2)
Jdot = (Q2j * qb1 - Qb2j * q1) * (I * fmpq(-1, 2)) + subj(Im3)
E['L4'] = Jdot - jr.dx() * xd
XIj = subj(Xi)
E['XI'] = XIj.dx()
print('identities built (%.1fs)' % (time.time() - t0), flush=True)


def xcoeffs(c):
    """coefficients of powers of x of an fmpq_mpoly -> {k: poly in the other vars}"""
    out = {}
    for exps, cf in c.to_dict().items():
        k = exps[0]
        e2 = (0,) + tuple(exps[1:])
        out.setdefault(k, {})[e2] = cf
    return {k: R.from_dict(d) for k, d in out.items()}


res = {'vars': VARS[1:], 'j_num': [str(jr.n.re), str(jr.n.im)], 'j_den': [jr.A, jr.B],
       'Xi_num': [str(XIj.n.re), str(XIj.n.im)], 'Xi_den': [XIj.A, XIj.B], 'eqs': {}}
for k, r in E.items():
    eqs = []
    for part in (r.n.re, r.n.im):
        cs = xcoeffs(part)
        for d in sorted(cs):
            if cs[d] != 0:
                eqs.append(str(cs[d]))
    res['eqs'][k] = eqs
    cre, cim = (xcoeffs(r.n.re) if r.n.re != 0 else {}), (xcoeffs(r.n.im) if r.n.im != 0 else {})
    res.setdefault('pairs', {})[k] = [[str(cre.get(d, Z)), str(cim.get(d, Z))] for d in sorted(set(cre) | set(cim))]
    print('   %s: x-coefficients with BOTH real and imaginary part nonzero: %d' % (
        k, sum(1 for d in set(cre) & set(cim) if cre[d] != 0 and cim[d] != 0)))
    degs = max(xcoeffs(r.n.re)) if r.n.re != 0 else -1
    print('%s: denominator q^%d qb^%d; numerator x-degree %d; %d nonzero coefficient equations (re+im); total terms %d'
          % (k, r.A, r.B, degs, len(eqs), len(r.n.re) + len(r.n.im)), flush=True)
(HERE / 'helical_system_general.json').write_text(json.dumps(res))
print('wrote helical_system_general.json (%.1fs)' % (time.time() - t0))
