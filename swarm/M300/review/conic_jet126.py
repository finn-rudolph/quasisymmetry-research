"""Referee engine for M300 result 2: the vacuum conic's tangent space from M126's own rows (jet126.py), mod p.

The conic's axis series at the symmetry point (kappa^2 = A + e there) is built here from M277's data with M277's
referee's dictionary (swarm/M277/review/m126_conic.py: Re Qt = -(kappa'/kappa + om0 a)/2, a = kappa'/(om kappa),
Im Qt = (om0/kappa^2 - tau)/2, Q = Qt e^{2 i Theta}, K = kappa e^{i Theta}, g = K' + 2 Kb Q, om0 = -n, hF = -n^2),
written anew (no code of the lane's conic_modp.py).  kappa^2 = A + e cos(2 om t), tau = J - om/kappa^2,
J = (om - n) A, om = s n, n^2 = N(A, s), e^2 = A^2 - 1.
Steps, at every sign choice (i, n, e, k = sqrt(A + e)):
  - (L2) on the dictionary series (the ODE K' = g - 2 Kb Q, g' = hF K - 2 gb Q reproduces K, g);
  - constants: (hFF, omF, omG) from C3, then (hFFF, lFF, lFG, lGG) from w11, e03, e12 and conjugates (all orders);
  - the series solved from the initial data by jet126.solve_series equals the dictionary series;
  - all rows vanish; the kernel and its projection (jet126.analyse).
Usage: swarm/sw run <ID> swarm/M300/review/conic_jet126.py conic M p:A:s [p:A:s ...]
"""
import sys
import time

import jet126 as J6
from sympy.ntheory.residue_ntheory import sqrt_mod

T0 = time.time()


def dict_series(p, ii, A, e, k, n, om, LL):
    inv = lambda a: pow(int(a) % p, -1, p)  # noqa: E731

    def smul(a, b):
        out = [0] * LL
        for i, x in enumerate(a):
            if x:
                for j in range(LL - i):
                    out[i + j] = (out[i + j] + x * b[j]) % p
        return out

    def sinv(a):
        out = [0] * LL
        out[0] = inv(a[0])
        for m in range(1, LL):
            out[m] = -sum(a[j] * out[m - j] for j in range(1, m + 1)) * out[0] % p
        return out

    def sder(a):
        return [(m + 1) * a[m + 1] % p for m in range(LL - 1)] + [0]

    def sint(a):
        return [0] + [a[m] * inv(m + 1) % p for m in range(LL - 1)]

    def sexp(a):
        out = [1] + [0] * (LL - 1)
        da = sder(a)
        for m in range(1, LL):
            out[m] = sum(da[j] * out[m - 1 - j] for j in range(m)) * inv(m) % p
        return out

    def ssqrt(a, r0):
        out = [r0 % p] + [0] * (LL - 1)
        i2 = inv(2 * r0)
        for m in range(1, LL):
            out[m] = (a[m] - sum(out[j] * out[m - j] for j in range(1, m))) * i2 % p
        return out
    add = lambda *xs: [sum(v) % p for v in zip(*xs)]  # noqa: E731
    sc = lambda a, c: [x * c % p for x in a]  # noqa: E731
    one = [1] + [0] * (LL - 1)
    Jx = (om - n) * A % p
    cos2 = [0] * LL
    fac = 1
    for j in range(LL):
        if j:
            fac = fac * j % p
        if j % 2 == 0:
            cos2[j] = (-1) ** (j // 2) * pow(2 * om, j, p) * inv(fac) % p
    kap2 = add(sc(one, A), sc(cos2, e))
    kap = ssqrt(kap2, k)
    assert smul(kap, kap) == kap2
    ik2 = sinv(kap2)
    tau = add(sc(one, Jx), sc(ik2, -om))
    th = sint(tau)
    E, Eb = sexp(sc(th, ii)), sexp(sc(th, -ii))
    K, Kb = smul(kap, E), smul(kap, Eb)
    r = smul(sder(kap), sinv(kap))
    om0 = -n % p
    a = sc(r, inv(om))
    reQ = sc(add(r, sc(a, om0)), -inv(2))
    imQ = sc(add(sc(ik2, om0), sc(tau, -1)), inv(2))
    Qt, Qtb = add(reQ, sc(imQ, ii)), add(reQ, sc(imQ, -ii))
    Q, Qb = smul(Qt, smul(E, E)), smul(Qtb, smul(Eb, Eb))
    g = add(sder(K), sc(smul(Kb, Q), 2))
    gb = add(sder(Kb), sc(smul(K, Qb), 2))
    return dict(K=K, Kb=Kb, g=g, gb=gb, Q=Q, Qb=Qb)


def nsol(p, A, s):
    return A * (4 * s - 5) * pow(2 * (A * A - 1) * (A * A + 1) * (s - 1) ** 2 * (2 * s - 3), -1, p) % p


if __name__ == '__main__':
    M = J6.M
    print('conic, M = %d' % M)
    summary = []
    for spec in J6.sys.argv[3:]:
        p, A, s = (int(x) for x in spec.split(':'))
        N = nsol(p, A, s)
        i0, n0, e0 = sqrt_mod(p - 1, p), sqrt_mod(N, p), sqrt_mod((A * A - 1) % p, p)
        assert i0 and n0 and e0
        for ii in (i0, p - i0):
            for n in (n0, p - n0):
                for e in (e0, p - e0):
                    k0 = sqrt_mod((A + e) % p, p)
                    assert k0
                    for k in (k0, p - k0):
                        t = time.time()
                        lab = 'p = %d, A = %d, s = %d, i = %d, n = %d, e = %d, k = %d' % (p, A, s, ii, n, e, k)
                        print(lab, flush=True)
                        R = J6.Ring(p, ii)
                        om = s * n % p
                        ds = dict_series(p, ii, A, e, k, n, om, J6.L + 2)   # index L exact (sder pads the last entry)
                        base = dict(K0=ds['K'][0], Kb0=ds['Kb'][0], g0=ds['g'][0], gb0=ds['gb'][0],
                                    q=ds['Q'][:J6.L], qb=ds['Qb'][:J6.L])
                        cv = {c: 0 for c in J6.CN}
                        cv['hF'] = (-n * n) % p
                        G, C = J6.build(R, base, cv)
                        l2 = all(int(G[nm][j, 0]) == ds[key][j] for nm, key in
                                 (('K0', 'K'), ('Kb0', 'Kb'), ('g0', 'g'), ('gb0', 'gb')) for j in range(J6.L))
                        cv, rk3, n3 = J6.solve_consts(R, base, cv, ['hFF', 'omF', 'omG'], ['C3'])
                        cv, rk4, n4 = J6.solve_consts(R, base, cv, ['hFFF', 'lFF', 'lFG', 'lGG'],
                                                      ['w11', 'e03', 'e03b', 'e12', 'e12b'])
                        init = dict(K0=base['K0'], Kb0=base['Kb0'], g0=base['g0'], gb0=base['gb0'],
                                    q=base['q'][:2], qb=base['qb'][:2])
                        sol, minors = J6.solve_series(R, init, cv)
                        same = sol['q'] == base['q'] and sol['qb'] == base['qb']
                        print('  (L2) on the dictionary series: %s; C3: %d rows, rank %d; level 4: %d rows, rank %d; '
                              'constants %s; omG = lFG = 0: %s; series from the initial data = dictionary series: %s; '
                              'minors units: %s' % (l2, n3, rk3, n4, rk4, cv, cv['omG'] == 0 and cv['lFG'] == 0, same,
                                                    all(minors)), flush=True)
                        out = J6.analyse(R, base, cv, 'p = %d' % p, extra_q=(ds['Q'][J6.L], ds['Qb'][J6.L]))
                        summary.append((lab, l2, same, out))
    print('\nSUMMARY (label: L2, series = dictionary, projected kernel dim, rank of flow/rot/scal, combined, '
          'Jacobian residues, nonzero rows)')
    for lab, l2, same, out in summary:
        print('  %s: %s %s %s' % (lab, l2, same, out))
    print('time %.0f s' % (time.time() - T0))
