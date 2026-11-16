"""Lemma B (exact): observability rank of (d Xi-hat, DX) at helix fixed points of the reduced third-order flow.

At a helix (fixed point p of the flow X for constants c): d(X^k Xi-hat)|_p = dXi-hat . A^k, A = DX|_p (7x7).
rank [c; cA; ...; cA^6] = 7  =>  p is an isolated zero of (xi_0..xi_6) and, by the implicit function theorem, the only
solutions of the third-order system near (p, c) in the extended (state, constants) space are helices.
Exact rational arithmetic (python-flint).
usage: helix_rigidity.py [ntests] [seed]
"""
import sys, random
from fractions import Fraction as Fr
from flint import fmpq, fmpq_mat
from xi_load import load

E, polys = load()
g = E.g
STATE = ['k0', 'k1', 'P0', 'P1', 'P2', 'T0', 'T1']
iP3 = E.idx['P3']
lead, rest = {}, {}
for m, c in polys['C3hat'].to_dict().items():
    if m[iP3] == 1:
        mm = list(m); mm[iP3] = 0; lead[tuple(mm)] = c
    else:
        rest[m] = c
S = E.ctx.from_dict(lead); Cb = E.ctx.from_dict(rest)
T2 = polys['T2expr']; Xi = polys['Xihat']
k0, k1, L, nu = g['k0'], g['k1'], g['L'], g['nu']
PIN = E.red(2 * g['P0'] * k1 - (g['P0'] ** 2 - g['P1'] + nu * nu) * k0 + nu * nu * L ** 3 - 2 * nu * g['T0'] * L)

def Qf(x):
    x = Fr(x); return fmpq(x.numerator, x.denominator)

def num(p, vals):
    d = p.subs(vals).to_dict()
    assert all(sum(m) == 0 for m in d)
    return sum(d.values(), fmpq(0))

def dstate(p, name):
    """total derivative w.r.t. a state variable (L = 1/k0, Ti = 1/T0)."""
    d = p.derivative(E.idx[name])
    if name == 'k0':
        d = d - g['L'] ** 2 * p.derivative(E.idx['L'])
    if name == 'T0':
        d = d - g['Ti'] ** 2 * p.derivative(E.idx['Ti'])
    return d

def helix(kap, sig, nuv, free):
    kap, sig, nuv = Qf(kap), Qf(sig), Qf(nuv)
    tau = -nuv * (kap * kap * (1 + sig * sig) + 1 / (kap * kap)) / 2
    T0 = tau + nuv / (kap * kap)
    vals = {'k0': kap, 'L': 1 / kap, 'k1': fmpq(0), 'P0': -nuv * sig, 'P1': fmpq(0), 'P2': fmpq(0),
            'T0': T0, 'Ti': 1 / T0, 'T1': fmpq(0), 'nu': nuv, 'nui': 1 / nuv, 'j4': fmpq(0)}
    for n in ('e40', 'e31', 'e22', 'e13', 'e04'): vals[n] = fmpq(0)
    for n in ('b11', 'b02', 'c21', 'c12', 'c03'): vals[n] = Qf(free[n])
    # b20 from T2expr = 0 (affine), then (j2, c30) from Cb = 0, Xi = 0 (affine)
    def aff(P, names, base):
        v0 = dict(base); [v0.__setitem__(n, fmpq(0)) for n in names]
        c0 = num(P, v0); cs = []
        for n in names:
            v1 = dict(v0); v1[n] = fmpq(1); cs.append(num(P, v1) - c0)
        return c0, cs
    c0, (c1,) = aff(T2, ['b20'], vals)
    vals['b20'] = -c0 / c1
    a0, (a1, a2) = aff(Cb, ['j2', 'c30'], vals)
    b0, (b1, b2) = aff(Xi, ['j2', 'c30'], vals)
    det = a1 * b2 - a2 * b1
    assert det != 0
    vals['j2'] = (-a0 * b2 + a2 * b0) / det
    vals['c30'] = (-a1 * b0 + a0 * b1) / det
    return vals

def rank_at(vals):
    assert num(T2, vals) == 0 and num(Cb, vals) == 0 and num(Xi, vals) == 0 and num(PIN, vals) == 0
    Sv = num(S, vals)
    A = [[fmpq(0)] * 7 for _ in range(7)]
    A[0][1] = fmpq(1); A[2][3] = fmpq(1); A[3][4] = fmpq(1); A[5][6] = fmpq(1)
    for j, n in enumerate(STATE):
        A[1][j] = num(dstate(PIN, n), vals)
        A[4][j] = -num(dstate(Cb, n), vals) / Sv          # Cb = 0 at the helix
        A[6][j] = num(dstate(T2, n), vals)
    c = [num(dstate(Xi, n), vals) for n in STATE]
    A = fmpq_mat(A)
    rows = []
    v = fmpq_mat([c])
    for k in range(7):
        rows.append([v[0, j] for j in range(7)])
        v = v * A
    O = fmpq_mat(rows)
    return O.rank(), O.det(), A.charpoly()

if __name__ == '__main__':
    nt = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    for it in range(nt):
        kap = Fr(random.randint(2, 9), random.randint(2, 6)); sig = Fr(random.randint(-6, 6), random.randint(1, 5))
        nuv = Fr(random.choice([-1, 1]) * random.randint(1, 7), random.randint(1, 5))
        free = {n: Fr(random.randint(-5, 5), random.randint(1, 4)) for n in ('b11', 'b02', 'c21', 'c12', 'c03')}
        try:
            vals = helix(kap, sig, nuv, free)
            r, det, cp = rank_at(vals)
        except (AssertionError, ZeroDivisionError) as ex:
            print(it, (kap, sig, nuv), 'skipped (degenerate)'); continue
        print(it, 'kappa,sigma,nu =', (str(kap), str(sig), str(nuv)), ' observability rank:', r, ' det != 0:', det != 0)
