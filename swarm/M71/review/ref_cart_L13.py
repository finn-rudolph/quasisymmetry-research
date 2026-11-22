"""Referee check of M71 (third engine, sympy sparse polynomials; no code from swarm/M25, swarm/M31 or swarm/M71 used).

(L13) of M27 / M25 against a direct Cartesian computation at random rational c-jets, parametrised by the c-jets
themselves (not by the line jets, as M71's symb_L13.py is): the line jets k_j, h_j, a_j, g_j are computed from chi by
their geometric definitions (lambda = c_1'/c_1 = k + i h; u = N/W, a = B_z u_y - B_y u_z; g = W/(2 k |B|^6)), the
stored polynomials (read from swarm/M71/runs/L13_polys.txt by an own parser) are evaluated there, and compared with
  E1 = D_{1,0}(0) + 2 k0 i T_{1,0}(0):        Re E1 = 0, Im E1 = -g0 R1, E1 independent of c_5(0)
  on T_{1,0}(0) = [x]T_{1,0} = 0 (c_5(0), c_5'(0) solved):
      T11_re + i T11_im = -2 i k0^2 (a0 + i)^2 (1 + a0^2) (Delta T)_{1,0}(0)
      D11_re + i D11_im =     k0   (a0 + i)^2 (1 + a0^2) (Delta D)_{1,0}(0)
Seeds < 100: gauge c_1(0) = 1. Seeds >= 100: random c_1(0) = mu e^(i theta) != 1, and the identities are checked with
the gauge factors of M71 Lemma B (T, D components w^1 scale by mu^-9 e^(-i theta), mu^-11 e^(-i theta); E1 is formed with
2 k0 mu^2 i T_{1,0}): this tests Lemma B too. chi = Re sum_m sum_j a_{m,j} |w|^(2j) c_m^(2j)(x) w^m (M25 Sec. 2.1), implemented here.
Usage: python swarm/M71/review/ref_cart_L13.py SEED [SEED ...]
"""
import sys, time, random, hashlib
from fractions import Fraction as Fr
from math import factorial, comb
from sympy import QQ
from sympy.polys.rings import ring

R, X, Y, Z, P0, Q0, P1, Q1 = ring('x y z p0 q0 p1 q1', QQ)   # p0 + i q0 = c_5(0), p1 + i q1 = c_5'(0)
ONE = R.one
ZERO = R.zero


def trunc(f, D):
    return R({m: c for m, c in f.items() if m[0] + m[1] + m[2] <= D})


def mul(a, b, D):
    return trunc(trunc(a, D) * trunc(b, D), D)


def der(f, i):
    return f.diff([X, Y, Z][i])


def grad(f):
    return [der(f, 0), der(f, 1), der(f, 2)]


def dot(u, v, D):
    return mul(u[0], v[0], D) + mul(u[1], v[1], D) + mul(u[2], v[2], D)


def cross(u, v, D):
    return [mul(u[1], v[2], D) - mul(u[2], v[1], D), mul(u[2], v[0], D) - mul(u[0], v[2], D),
            mul(u[0], v[1], D) - mul(u[1], v[0], D)]


def lap(f):
    return der(der(f, 0), 0) + der(der(f, 1), 1) + der(der(f, 2), 2)


def wpow(m):
    """(y + i z)^m = P + i Q"""
    P, Q = ZERO, ZERO
    for r in range(m + 1):
        t = comb(m, r) * Y ** (m - r) * Z ** r
        if r % 4 == 0:
            P += t
        elif r % 4 == 1:
            Q += t
        elif r % 4 == 2:
            P -= t
        else:
            Q -= t
    return P, Q


def chi_of(cs, D):
    """cs: m -> list of complex Taylor coefficients (re, im) (ring elements) of c_m(x); chi to total degree D"""
    out = ZERO
    rho2 = Y ** 2 + Z ** 2
    for m, co in cs.items():
        P, Q = wpow(m)
        for j in range(0, (D - m) // 2 + 1):
            amj = Fr((-1) ** j * factorial(m), 4 ** j * factorial(j) * factorial(j + m))
            for n in range(2 * j, len(co)):        # c_m^(2j)(x) = sum_n C_n n!/(n-2j)! x^(n-2j)
                if n - 2 * j + 2 * j + m > D:
                    continue
                cr, ci = co[n]
                f = QQ(amj.numerator * factorial(n) // factorial(n - 2 * j), amj.denominator)
                out += f * X ** (n - 2 * j) * rho2 ** j * (cr * P - ci * Q)
    return trunc(out, D)


def coef(f, e):
    """coefficient of x^e0 y^e1 z^e2 (a polynomial in p0, q0, p1, q1)"""
    return R({(0, 0, 0) + m[3:]: c for m, c in f.items() if m[:3] == tuple(e)})


def c10(f, i):
    """[x^i] of the w-coefficient f_{1,0} = (f_y - i f_z)/2 on l: (re, im)"""
    return coef(f, (i, 1, 0)) * QQ(1, 2), -coef(f, (i, 0, 1)) * QQ(1, 2)


def num(f):
    assert all(m[3:] == (0, 0, 0, 0) for m in f.keys()), 'not a number'
    return Fr(int(f.coeff(ONE).numerator), int(f.coeff(ONE).denominator)) if f != 0 else Fr(0)


# ---------------------------------------------------------------- truncated series in x with Fraction coefficients
def smul(a, b, n):
    return [sum((a[i] * b[k - i] for i in range(k + 1)), Fr(0)) for k in range(n + 1)]


def sinv(a, n):
    r = [Fr(0)] * (n + 1)
    r[0] = 1 / a[0]
    for k in range(1, n + 1):
        r[k] = -r[0] * sum((a[i] * r[k - i] for i in range(1, k + 1)), Fr(0))
    return r


def sder(a):
    return [a[i + 1] * (i + 1) for i in range(len(a) - 1)]


def read_l13(path):
    names, polys, cur = None, {}, None
    for line in open(path):
        t = line.split()
        if not t or t[0].startswith('#'):
            continue
        if t[0] == 'vars':
            names = t[1:]
        elif t[0] == 'poly':
            cur = t[1]
            polys[cur] = []
        elif t[0] == 'end':
            cur = None
        else:
            polys[cur].append((Fr(t[0]), [int(v) for v in t[1:]]))
    return names, polys


def evalp(terms, names, val):
    s = Fr(0)
    for c, e in terms:
        t = c
        for n, k in zip(names, e):
            if k:
                t *= val[n] ** k
        s += t
    return s


def run(seed, path):
    t0 = time.time()
    rng = random.Random(seed)
    rq = lambda: Fr(rng.randint(-6, 6), rng.randint(1, 5))
    q = lambda v: QQ(v.numerator, v.denominator) * ONE
    c1 = [(Fr(1), Fr(0))] + [(rq(), rq()) for _ in range(6)]     # c_1(0) = 1 (gauge)
    if seed >= 100:
        c1[0] = (rq() or Fr(2), rq() or Fr(-1))                    # general c_1(0): Lemma B's gauge factors
    m2 = c1[0][0] ** 2 + c1[0][1] ** 2                             # mu^2 = |c_1(0)|^2
    c3 = [(rq(), rq()) for _ in range(5)]
    c5_2, c7 = (rq(), rq()), (rq(), rq())                          # c_5''(0)/2 and c_7(0): stage 7, must drop out
    cs_sym = {1: [(q(a), q(b)) for a, b in c1], 3: [(q(a), q(b)) for a, b in c3],
              5: [(P0, Q0), (P1, Q1), (q(c5_2[0]), q(c5_2[1]))], 7: [(q(c7[0]), q(c7[1]))]}
    # ---- pass 1: chi to degree 6 with c_5(0), c_5'(0) symbolic: T, D exact to degree 2
    chi = chi_of(cs_sym, 6)
    assert trunc(lap(chi), 4) == 0, 'not harmonic'
    B = grad(chi); F = dot(B, B, 5); gF = grad(F); G = dot(B, gF, 4); gG = grad(G); H = dot(B, gG, 3)
    N = cross(gF, gG, 3); W = dot(N, B, 3)
    T = dot(N, grad(H), 2); D = dot(N, grad(W), 2)
    T10, T10p, D10 = c10(T, 0), c10(T, 1), c10(D, 0)
    k0 = (c1[1][0] * c1[0][0] + c1[1][1] * c1[0][1]) / m2          # Re lambda(0) = Re c_1'(0)/c_1(0)
    E1r = D10[0] - 2 * k0 * m2 * T10[1]                            # D_{1,0} + 2 k0 mu^2 i T_{1,0}
    E1i = D10[1] + 2 * k0 * m2 * T10[0]
    cb = (c1[0][0] / m2 ** 6, -c1[0][1] / m2 ** 6)                 # fD = conj(c_1(0)) / mu^12 (D gauge factor)
    ReE1 = q(cb[0]) * E1r - q(cb[1]) * E1i
    ImE1 = q(cb[0]) * E1i + q(cb[1]) * E1r
    e1_free = all(m[3:] == (0, 0, 0, 0) for f in (ReE1, ImE1) for m in f.keys())
    # solve T_{1,0}(0) = [x] T_{1,0} = 0 (affine in p0, q0, p1, q1)
    from sympy import Matrix, Rational
    eqs = [T10[0], T10[1], T10p[0], T10p[1]]
    gens = [P0, Q0, P1, Q1]
    M = Matrix(4, 4, lambda i, j: Rational(str(eqs[i].coeff(gens[j]))))
    rhs = Matrix(4, 1, lambda i, j: -Rational(str(eqs[i].coeff(ONE))))
    lin = all(sum(m[3:]) <= 1 for f in eqs for m in f.keys())
    sol = M.LUsolve(rhs)
    sol = [Fr(int(v.p), int(v.q)) for v in sol]
    # ---- pass 2: chi to degree 7 with c_5(0), c_5'(0) at the solution: T, D exact to degree 3
    cs_num = dict(cs_sym)
    cs_num[5] = [(q(sol[0]), q(sol[1])), (q(sol[2]), q(sol[3])), (q(c5_2[0]), q(c5_2[1]))]
    chi = chi_of(cs_num, 7)
    assert trunc(lap(chi), 5) == 0, 'not harmonic'
    B = grad(chi); F = dot(B, B, 6); gF = grad(F); G = dot(B, gF, 5); gG = grad(G); H = dot(B, gG, 4)
    N = cross(gF, gG, 4); W = dot(N, B, 4)
    T = dot(N, grad(H), 3); D = dot(N, grad(W), 3)
    t10 = [num(v) for v in c10(T, 0) + c10(T, 1)]
    LT = [num(v) for v in c10(lap(T), 0)]
    LD = [num(v) for v in c10(lap(D), 0)]
    d10 = [num(v) for v in c10(D, 0)]                              # E1 at the solution (T_{1,0}(0) = 0)
    E1b = [cb[0] * d10[0] - cb[1] * d10[1], cb[0] * d10[1] + cb[1] * d10[0]]
    # ---- line jets from the geometric definitions
    n = 4
    c1r = [a for a, b in c1][:n + 2]; c1i = [b for a, b in c1][:n + 2]
    # lambda = c_1'/c_1
    den = sinv([u + v for u, v in zip(smul(c1r, c1r, n + 1), smul(c1i, c1i, n + 1))], n + 1)
    dr, di = sder(c1r), sder(c1i)
    lr = [u + v for u, v in zip(smul(dr, smul(c1r, den, n), n), smul(di, smul(c1i, den, n), n))]
    li = [u - v for u, v in zip(smul(di, smul(c1r, den, n), n), smul(dr, smul(c1i, den, n), n))]
    By = [num(coef(B[1], (i, 0, 0))) for i in range(n + 1)]
    Bz = [num(coef(B[2], (i, 0, 0))) for i in range(n + 1)]
    Ny = [num(coef(N[1], (i, 0, 0))) for i in range(n + 1)]
    Nz = [num(coef(N[2], (i, 0, 0))) for i in range(n + 1)]
    Wl = [num(coef(W, (i, 0, 0))) for i in range(n + 1)]
    iW = sinv(Wl, n)
    aser = smul([u - v for u, v in zip(smul(Bz, Ny, n), smul(By, Nz, n))], iW, n)
    b2 = [u + v for u, v in zip(smul(By, By, n), smul(Bz, Bz, n))]
    b6 = smul(b2, smul(b2, b2, n), n)
    gser = smul(Wl, sinv([2 * v for v in smul(lr[:n + 1], b6, n)], n), n)
    # consistency of the geometric k with b'/b: (b^2)'/2 = k b^2
    kchk = all(u == v for u, v in zip(smul(lr[:n], b2[:n], n - 1), [w / 2 for w in sder(b2)]))
    val = {}
    for j in range(n + 1):
        val['k%d' % j] = lr[j] * factorial(j)
        val['h%d' % j] = li[j] * factorial(j)
        val['a%d' % j] = aser[j] * factorial(j)
        val['g%d' % j] = gser[j] * factorial(j)
    names, polys = read_l13(path)
    st = {nm: evalp(polys[nm], names, val) for nm in polys}
    a0, g0 = val['a0'], val['g0']
    # complex arithmetic on (re, im) pairs of Fractions
    cm = lambda u, v: (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])
    fac = cm((a0, Fr(1)), (a0, Fr(1)))
    fac = (fac[0] * (1 + a0 ** 2), fac[1] * (1 + a0 ** 2))         # (a0 + i)^2 (1 + a0^2)
    fT = (c1[0][0] / m2 ** 5, -c1[0][1] / m2 ** 5)                # conj(c_1(0)) / mu^10 (T gauge factor)
    predT = cm((Fr(0), -2 * k0 ** 2), cm(fac, cm(fT, (LT[0], LT[1]))))
    predD = cm((k0, Fr(0)), cm(fac, cm(cb, (LD[0], LD[1]))))
    res = dict(
        harmonic=True,
        geometric_k_is_bprime_over_b=kchk,
        k0_geometric=(val['k0'] == k0),
        E1_free_of_c5=e1_free,
        ReE1_zero=(num(ReE1) == 0),
        ImE1_eq_minus_g0_R1=(num(ImE1) == -g0 * st['R1_im']),
        E1_at_solution_same=(E1b[0] == 0 and E1b[1] == num(ImE1)),
        T10_affine=lin,
        T10_zero_at_solution=all(v == 0 for v in t10),
        T11=(predT == (st['T11_re'], st['T11_im'])),
        D11=(predD == (st['D11_re'], st['D11_im'])),
        T11_nonzero=(st['T11_re'] != 0 and st['T11_im'] != 0),
        D11_nonzero=(st['D11_re'] != 0 and st['D11_im'] != 0),
        # negative control: the wrong extra factor (no (a0 + i)^2 (1 + a0^2)) must fail
        control=(cm((Fr(0), -2 * k0 ** 2), cm(fT, (LT[0], LT[1]))) != (st['T11_re'], st['T11_im'])),
    )
    ok = all(res.values())
    print('seed %d: k0 = %s, a0 = %s, g0 = %s, R1 = %s; %s -> %s (%.1f s)' % (
        seed, k0, a0, g0, st['R1_im'], res, 'OK' if ok else 'FAIL', time.time() - t0), flush=True)
    return ok


if __name__ == '__main__':
    path = 'swarm/M71/runs/L13_polys.txt'
    print(path, 'sha256', hashlib.sha256(open(path, 'rb').read()).hexdigest())
    oks = [run(int(s), path) for s in (sys.argv[1:] or ['1'])]
    print('ALL OK' if all(oks) else 'FAILED', '(%d seeds)' % len(oks))
