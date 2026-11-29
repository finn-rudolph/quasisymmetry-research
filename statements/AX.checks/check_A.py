"""Test A: qexp's model (the project's line-system coordinates) -> chi -> the quantities of STATEMENT.md.
Test A': random chi in normal form (my construction) -> quantities -> qexp's line_series reproduces c_1, c_3.
Test M40: Hess chi(0), Du(0) in M40's frame."""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M31')
from flint import fmpq
from mine import *
from qexp import QEng


def tofr(q):
    return Fr(int(q.p), int(q.q))


def F2q(f):
    return fmpq(f.numerator, f.denominator)


def qexp_chi(L, h0, g0, s0, rng):
    E = QEng(L, h0=str(h0), g0=str(g0), s0=str(s0), verbose=False)
    chi_ser, ls = E.chi_at_stage(L)
    vals = {}
    for nm in E.names:
        if nm == 'h0': vals[nm] = h0
        elif nm == 'g0': vals[nm] = g0
        elif nm == 's0': vals[nm] = s0
        elif nm == 'zg': vals[nm] = Fr(1) / g0
        else: vals[nm] = rand_q(rng)
    args = [F2q(vals[nm]) for nm in E.names]
    chi = {}
    for k, p in chi_ser[0].items():
        v = tofr(p(*args))
        if v != 0:
            chi[k] = v
    return chi, vals


def testA(L, seed):
    rng = random.Random(seed)
    h0, g0, s0 = rand_q(rng), rand_q(rng), rand_q(rng)
    while g0 == 0:
        g0 = rand_q(rng)
    chi, vals = qexp_chi(L, h0, g0, s0, rng)
    assert is_sigma_odd(chi), 'not sigma-odd'
    assert not laplacian(chi), 'not harmonic'
    J = Jet(chi, L - 3)
    nf = J.normal_form()
    ok = (nf['chi_y'] == 1 and nf['chi_z'] == 0 and nf['chi_xy'] == 1 and nf['W0'] != 0)
    h0m, g0m = J.params()
    u0 = [J.c(J.u[i]) for i in range(3)]
    ok &= (u0 == [0, 1, 0])                      # axis-type: u(0) = e_y = B(0)
    ok &= (h0m == h0 and g0m == g0)
    s = J.s_series(L - 4)
    m = J.m_series(L - 3)
    a = J.a_series(L - 3)
    ok &= (s[0] == s0)
    for j in range(1, L - 3):
        ok &= (s[j] == vals['s%dv' % j])
    ok &= (m[0] == (1, 0)) and (m[1] == (-1, h0 - g0 / 2 - 2 * s0))
    for j in range(2, L - 2):
        ok &= (m[j] == (vals['nr%d' % j], vals['ni%d' % j]))
    ok &= (a[0] == 0) and (a[1] == g0 / 2 - 2 * h0 + 2 * s0)
    for j in range(2, L - 2):
        ok &= (a[j] == vals['a%dv' % j])
    # u_x = 0 on l (to the order computed)
    ok &= all(v == 0 for v in J.line(J.u[0], L - 3))
    # M40's normal form: frame (x, y, z)_40 = (x, -z, y)_31
    R = [[1, 0, 0], [0, 0, -1], [0, 1, 0]]
    Hs = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            Hs[i][j] = J.c(d(d(chi, i), j))
    Du = [[J.c(d(J.u[i], j)) for j in range(3)] for i in range(3)]   # (Du)_{ij} = d_j u_i
    def conj(M):
        return [[sum(R[i][k] * M[k][l] * R[j][l] for k in range(3) for l in range(3)) for j in range(3)] for i in range(3)]
    H40, Du40 = conj(Hs), conj(Du)
    h, g, sv = h0, g0, s0
    H40exp = [[0, h, 1], [h, 0, 0], [1, 0, 0]]
    Du40exp = [[0, h - g / 2, 1], [2 * sv - h + g / 2, 0, 0], [-1, 0, 0]]
    okM40 = (H40 == H40exp and Du40 == Du40exp)
    print('A  L=%d seed=%d (h0,g0,s0)=(%s,%s,%s): quantities match qexp: %s; M40 normal form: %s'
          % (L, seed, h0, g0, s0, ok, okM40))
    if not okM40:
        print('   H40', H40, '\n   Du40', Du40, '\n   exp', Du40exp)
    return ok and okM40


def axis_type_chi(rng, deg, h0, extra=None):
    """random normal-form chi of degree deg with u(0) parallel to B(0): solve the last cubic coefficient.
    extra: optional (target g0): also solve the second-to-last cubic coefficient for W(0) = 2 g0."""
    bas3 = odd_basis(3)
    base, coeffs = random_normal_chi(rng, deg, h0)
    bas, cs = coeffs[3]
    base3 = add(base, scale(add(scale(bas[3], cs[3]), scale(bas[2], cs[2])), -1))  # remove the two last cubic terms
    def quants(t2, t3):
        chi = add(base3, add(scale(bas[2], t2), scale(bas[3], t3)))
        J = Jet(trunc(chi, 3), 0)
        return J.c(J.N[2]), J.c(J.W), chi
    # N_z(0) and W(0) are affine in (t2, t3)
    nz00, w00, _ = quants(0, 0); nz10, w10, _ = quants(1, 0); nz01, w01, _ = quants(0, 1)
    if extra is None:
        t2 = cs[2]
        # nz00 + (nz10-nz00) t2 + (nz01-nz00) t3 = 0
        t3 = -(nz00 + (nz10 - nz00) * t2) / (nz01 - nz00)
    else:
        g0 = extra
        a11, a12, b1 = nz10 - nz00, nz01 - nz00, -nz00
        a21, a22, b2 = w10 - w00, w01 - w00, 2 * g0 - w00
        det = a11 * a22 - a12 * a21
        t2 = (b1 * a22 - a12 * b2) / det
        t3 = (a11 * b2 - a21 * b1) / det
    return quants(t2, t3)[2]


def testAprime(L, seed):
    rng = random.Random(seed)
    h0 = rand_q(rng)
    chi = axis_type_chi(rng, L + 2, h0)
    J = Jet(chi, L - 1)
    h0m, g0m = J.params()
    assert h0m == h0
    u0 = [J.c(J.u[i]) for i in range(3)]
    assert u0 == [0, 1, 0], u0
    s = J.s_series(L - 3); m = J.m_series(L - 1); a = J.a_series(L - 1)
    g0, s0 = g0m, s[0]
    ok = (m[0] == (1, 0) and m[1] == (-1, h0 - g0 / 2 - 2 * s0) and a[0] == 0 and a[1] == g0 / 2 - 2 * h0 + 2 * s0)
    E = QEng(L, h0=str(h0), g0=str(g0), s0=str(s0), verbose=False)
    vals = {'h0': h0, 'g0': g0, 's0': s0, 'zg': 1 / g0}
    for j in range(2, L):
        vals['a%dv' % j] = a[j]; vals['nr%d' % j] = m[j][0]; vals['ni%d' % j] = m[j][1]
    for j in range(1, L - 2):
        vals['s%dv' % j] = s[j]
    args = [F2q(vals.get(nm, Fr(0))) for nm in E.names]
    ls = E.line_series(L)
    c1q = [(tofr(ls['c1'][0][j](*args)), tofr(ls['c1'][1][j](*args))) for j in range(L)]
    c3q = [(tofr(ls['c3'][0][j](*args)), tofr(ls['c3'][1][j](*args))) for j in range(L - 2)]
    c1m = J.c_m(1, L - 1); c3m = J.c_m(3, L - 3)
    ok &= (c1q == c1m and c3q == c3m)
    print("A' L=%d seed=%d (h0,g0,s0)=(%s,%s,%s): qexp line_series reproduces c_1 (orders 0..%d), c_3 (0..%d): %s"
          % (L, seed, h0, g0, s0, L - 1, L - 3, ok))
    return ok


if __name__ == '__main__':
    allok = True
    for L, seed in [(6, 1), (7, 2), (8, 3), (8, 4)]:
        allok &= testA(L, seed)
    for L, seed in [(6, 11), (7, 12), (8, 13)]:
        allok &= testAprime(L, seed)
    print('ALL OK' if allok else 'FAILURE')
