"""
TEST (exception granted in INBOX.md, 2026-11-30 22:11): does (R4) have non-constant (non-Killing) solutions over C?

Reduced system of Proposition 7.1, complexified (K, Kb, g, gb, Q, Qb, Q', Qb', J independent complex variables):
    K' = g - 2 Kb Q,  g' = hF K - 2 gb Q,  (conjugate equations),
    Q'' = Q2(K,g,Q,Q',J)                 from (I)  C3 = 0   (and Qb'' likewise),
    J'  = (Qb' Q'' - Q' Qb'')/(2i) + Im(Qb Q''')   with Im(Qb Q''') from (II)  w11 = 0,
    Xi4 := E4|_{hFFF=0} / (K Kb)^3  must be constant along the solution (III).
Phi_k := k-th Taylor coefficient in s of Xi4 along the solution through a point, k >= 1.
A point is on a level-<=4 solution iff Phi_k = 0 for all k >= 1.  Killing points satisfy all of them.
Unknowns after fixing K = 1: x = (Kb, g, gb, Q, Qb, Q1, Qb1, J; hF, hFF, omF, omG, lFF, lFG, lGG) in C^15.
The remaining gauge freedom (scaling) is fixed by a normalisation that excludes the Killing points.

This file: symbolic preparation + numerical series machinery + self-test at a Killing datum.
"""
import sys, time, pickle, os
import numpy as np
import dalg, level4
from dalg import P, I, Fraction as Fr
from level4 import compute, cj, K, Kb, g, gb, Q, Qb

CACHE = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'r4_polys.pkl')
VARS = ['K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J', 'u0', 'ub0', 'q0', 'qb0',
        'hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
STATE = ['K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J']
CONST = ['hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']


def prepare():
    d = compute(3, verbose=False)
    dalg.INV_PAIRS = [('K0', 'u0'), ('Kb0', 'ub0'), ('Q0', 'q0'), ('Qb0', 'qb0')]
    u, ub, q, qb = (P.var(v) for v in ('u0', 'ub0', 'q0', 'qb0'))
    base_rule = level4.rule

    def rule(v):
        if v == 'q0':
            return -(q * q) * P.var('Q1')
        if v == 'qb0':
            return -(qb * qb) * P.var('Qb1')
        return base_rule(v)
    dalg.set_derivation(rule)
    C3, w11, e03 = d['C3'], d['w11'], d['e03']
    half = P.const(Fr(1, 2))
    Q2, Qb2, Q3, Qb3 = (P.var(v) for v in ('Q2', 'Qb2', 'Q3', 'Qb3'))
    J = P.var('J')
    Ra2 = C3 - 8 * K * Kb * (Qb * Q2 + Q * Qb2)
    A2 = -(Ra2 * u * ub) / 8
    Q2s = (A2 * half + I * J) * qb
    Qb2s = (A2 * half - I * J) * q
    Rb = (w11 - 16 * I * (Qb * Q3 - Q * Qb3))
    assert 'Q3' not in Rb.vars() and 'Qb3' not in Rb.vars()
    ImQQ3 = Rb.subs({'Q2': Q2s, 'Qb2': Qb2s}) / 32          # Im(Qb0 Q3) on shell
    # E4 as in reduce4.py
    DC3 = C3.D(); D2C3 = DC3.D(); Dw11 = w11.D()

    def solve_top(pa, pb, n):
        Qn, Qbn = P.var(f'Q{n}'), P.var(f'Qb{n}')
        Ra = pa - 8 * K * Kb * (Qb * Qn + Q * Qbn)
        Rbb = pb - 16 * I * (Qb * Qn - Q * Qbn)
        A = -(Ra * u * ub) / 8
        Bv = (I * Rbb) / 16
        return (A + Bv) * half * qb, (A - Bv) * half * q
    Q3s, Qb3s = solve_top(DC3, w11, 3)
    Q4s, Qb4s = solve_top(D2C3, Dw11, 4)
    r03 = e03.subs({'Q4': Q4s, 'Qb4': Qb4s}).subs({'Q3': Q3s, 'Qb3': Qb3s}).subs({'Q2': Q2s, 'Qb2': Qb2s})
    E4 = r03 * Kb * Kb * Kb
    Xi = (E4.subs({'hFFF': P()})) * (u * ub) ** 3 * 6       # Xi4; E4 = (|K|^6/6)(Xi4 - hFFF)
    out = {}
    for name, p in (('Q2', Q2s), ('Qb2', Qb2s), ('ImQQ3', ImQQ3), ('Xi', Xi)):
        for v in p.vars():
            assert v in VARS or v == 'I', (name, v)
        out[name] = compile_poly(p)
    pickle.dump(out, open(CACHE, 'wb'))
    return out


def compile_poly(p):
    """-> (coef array (n,), index array (n, maxf)) ; index len(VARS) = the constant series 1"""
    vi = {v: k for k, v in enumerate(VARS)}
    one = len(VARS)
    coefs, rows = [], []
    for mono, c in p.d.items():
        cf = complex(c.numerator) / c.denominator
        fac = []
        for v, e in mono:
            if v == 'I':
                cf *= (1j) ** e
            else:
                fac += [vi[v]] * e
        coefs.append(cf); rows.append(fac)
    mf = max(len(r) for r in rows)
    idx = np.array([r + [one] * (mf - len(r)) for r in rows], dtype=np.int64)
    return np.array(coefs, dtype=complex), idx


def load():
    if os.path.exists(CACHE):
        return pickle.load(open(CACHE, 'rb'))
    return prepare()


# ----------------------------------------------------------------------------- series machinery (numpy, complex)
def bconv(A, B):
    """batched truncated product of series: A, B of shape (n, L)"""
    L = A.shape[1]
    C = np.zeros_like(A)
    for i in range(L):
        C[:, i:] += A[:, i:i + 1] * B[:, :L - i]
    return C


def sinv(a):
    """inverse of a series a (1-D, a[0] != 0)"""
    L = len(a)
    b = np.zeros(L, dtype=complex)
    b[0] = 1 / a[0]
    for k in range(1, L):
        b[k] = -b[0] * np.dot(a[1:k + 1], b[k - 1::-1][:k])
    return b


def smul(a, b):
    L = len(a)
    return np.convolve(a, b)[:L]


def evalpoly(cp, S):
    coef, idx = cp
    acc = S[idx[:, 0]].copy()
    for f in range(1, idx.shape[1]):
        acc = bconv(acc, S[idx[:, f]])
    return coef @ acc


def integrate(a, a0):
    L = len(a)
    out = np.zeros(L, dtype=complex)
    out[0] = a0
    out[1:] = a[:L - 1] / np.arange(1, L)
    return out


def solve_series(polys, state0, consts, L):
    """power series solution of the reduced system; state0: dict of the 9 initial values; returns series array S"""
    nv = len(VARS)
    S = np.zeros((nv + 1, L), dtype=complex)
    S[nv, 0] = 1.0
    vi = {v: k for k, v in enumerate(VARS)}
    for v in STATE:
        S[vi[v], 0] = state0[v]
    for v in CONST:
        S[vi[v], 0] = consts[v]
    hF = consts['hF']
    for it in range(L):
        for a, b in (('K0', 'u0'), ('Kb0', 'ub0'), ('Q0', 'q0'), ('Qb0', 'qb0')):
            S[vi[b]] = sinv(S[vi[a]])
        Kc, Kbc, gc, gbc, Qc, Qbc, P1, Pb1, Jc = (S[vi[v]] for v in STATE)
        Q2 = evalpoly(polys['Q2'], S)
        Qb2 = evalpoly(polys['Qb2'], S)
        im3 = evalpoly(polys['ImQQ3'], S)
        rhs = {
            'K0': gc - 2 * smul(Kbc, Qc), 'Kb0': gbc - 2 * smul(Kc, Qbc),
            'g0': hF * Kc - 2 * smul(gbc, Qc), 'gb0': hF * Kbc - 2 * smul(gc, Qbc),
            'Q0': P1, 'Qb0': Pb1, 'Q1': Q2, 'Qb1': Qb2,
            'J': (smul(Pb1, Q2) - smul(P1, Qb2)) / 2j + im3,
        }
        for v in STATE:
            S[vi[v]] = integrate(rhs[v], state0[v])
    for a, b in (('K0', 'u0'), ('Kb0', 'ub0'), ('Q0', 'q0'), ('Qb0', 'qb0')):
        S[vi[b]] = sinv(S[vi[a]])
    return S


def Phi(polys, state0, consts, N):
    """Taylor coefficients 0..N of Xi4 along the solution (index 0 is the value = hFFF)"""
    S = solve_series(polys, state0, consts, N + 2)
    return evalpoly(polys['Xi'], S)[:N + 1], S


if __name__ == '__main__':
    t0 = time.time()
    polys = prepare()
    print("prepared: terms Q2 %d, ImQQ3 %d, Xi %d  (%.1fs)" % (len(polys['Q2'][0]), len(polys['ImQQ3'][0]), len(polys['Xi'][0]), time.time() - t0))
    # self-test at the Killing datum p0 of Theorem 5: all Phi_k (k >= 1) must vanish, Phi_0 = hFFF
    tau0 = 1.0; Q0 = 0.1 + 0.2j; K0 = 1.0 + 0j; g0 = 1j * tau0 * K0 + 2 * np.conj(K0) * Q0
    st = {'K0': K0, 'Kb0': np.conj(K0), 'g0': g0, 'gb0': np.conj(g0), 'Q0': Q0, 'Qb0': np.conj(Q0),
          'Q1': 2j * tau0 * Q0, 'Qb1': np.conj(2j * tau0 * Q0), 'J': 0j}
    cs = {'hF': -0.8, 'hFF': -616 / 125, 'omF': 0.3, 'omG': -0.2, 'lFF': -11241 / 700, 'lFG': 0.4, 'lGG': 0.5}
    t0 = time.time()
    ph, S = Phi(polys, st, cs, 16)
    print("Killing datum p0: Phi_0 = %.10f (hFFF = %.10f); max |Phi_k|, k=1..16: %.2e  (%.2fs per evaluation)" % (
        ph[0].real, 1424911 / 21875, np.abs(ph[1:]).max(), time.time() - t0))
    # a random non-Killing point: Phi_k generically nonzero
    rng = np.random.default_rng(0)
    st2 = {v: st[v] + 0.1 * (rng.normal() + 1j * rng.normal()) for v in STATE}
    ph2, _ = Phi(polys, st2, cs, 8)
    print("perturbed point: |Phi_1..4| =", np.abs(ph2[1:5]))
