"""Exact (mod p) adapted-coordinate jets of a helically symmetric equilibrium, and its rigidity kernel.

u_h = (-k y, k x, 1) (screw Killing field), xi = theta - k z, psi_h = a(r) + delta h(r) cos(m xi),
B = (u_h x grad psi_h + Ch u_h)/(1 + k^2 r^2),  helical Grad-Shafranov with constant Ch and p' = P1:
  a'' + (1/r - 2k^2 r/(1+k^2r^2)) a' = -2 k Ch/(1+k^2r^2) - (1+k^2r^2) P1          (sign conventions are checked
  h'' + (1/r - 2k^2 r/(1+k^2r^2)) h' - m^2 (1+k^2r^2)/r^2 h = 0                     by the force-balance assert)
a, h are series solutions about r0 with rational Cauchy data (so jets are rational; h is a combination of the
two Bessel-type solutions).  The asserts (flow, det g = 1, C and p' independent of t) verify that the result is
a quasisymmetric equilibrium in normal form.
"""
import sys
import numpy as np
from serp import Ser, P, inv_mod
from seed import q


def helical_seed(n, k, Ch, P1, m, delta, r0, a1, h0, h1, g0='0', g1='0', sgn=1, k0=1, verbose=True):
    k, Ch, P1, delta, r0, a1, h0, h1, g0, g1, k0 = (q(v) for v in (k, Ch, P1, delta, r0, a1, h0, h1, g0, g1, k0))
    m = int(m)
    one = Ser.const(1, n)
    rho = Ser.var(0, n)
    r1 = one * r0 + rho
    w2 = one + r1 * r1 * (k * k % P)                 # 1 + k^2 r^2
    c1 = r1.inv() - r1 * (2 * k * k % P) * w2.inv()  # 1/r - 2k^2 r/(1+k^2r^2)
    rhs_a = -(w2.inv() * (2 * k * Ch % P)) * sgn - w2 * P1
    A1 = one * a1
    for _ in range(n + 1):
        A1 = one * a1 + (rhs_a - c1 * A1).integ(0)
    hh, H1 = one * h0, one * h1
    c0 = w2 * r1.inv() * r1.inv() * (m * m)
    for _ in range(n + 1):
        hh, H1 = one * h0 + H1.integ(0), one * h1 + (c0 * hh - c1 * H1).integ(0)
    gg, G1 = one * g0, one * g1                      # second radial solution, multiplies sin(m xi)
    for _ in range(n + 1):
        gg, G1 = one * g0 + G1.integ(0), one * g1 + (c0 * gg - c1 * G1).integ(0)
    gc = [int(gg.a[j, 0]) for j in range(n + 1)]
    G1c = [int(G1.a[j, 0]) for j in range(n + 1)]
    A1c = [int(A1.a[j, 0]) for j in range(n + 1)]
    hc = [int(hh.a[j, 0]) for j in range(n + 1)]
    H1c = [int(H1.a[j, 0]) for j in range(n + 1)]
    ac = [0] + [A1c[j] * inv_mod(j + 1) % P for j in range(n)]

    def comp(co, d):
        res = Ser.const(co[-1], n)
        for c in co[-2::-1]:
            res = res * d + Ser.const(c, n)
        return res

    def trig(x):
        cs, sn = Ser.const(1, n), Ser.const(0, n)
        term = Ser.const(1, n)
        for j in range(1, n + 1):
            term = term * x * inv_mod(j)
            if j % 4 == 1: sn = sn + term
            elif j % 4 == 2: cs = cs - term
            elif j % 4 == 3: sn = sn - term
            else: cs = cs + term
        return cs, sn

    def atan(x):
        res, pw = Ser.const(0, n), x
        for j in range(0, n + 1):
            if 2 * j + 1 > n:
                break
            res = res + pw * (inv_mod(2 * j + 1) * (1 if j % 2 == 0 else P - 1) % P)
            pw = pw * x * x
        return res

    def Bfield(X):
        r2 = X[0] * X[0] + X[1] * X[1]
        r = r2.sqrt(r0)
        d = r - one * r0
        xi = atan(X[1] * X[0].inv()) - X[2] * k
        cs, sn = trig(xi * m)
        psir = comp(A1c, d) + (comp(H1c, d) * cs + comp(G1c, d) * sn) * delta
        psix = (comp(gc, d) * cs - comp(hc, d) * sn) * (delta * m % P)
        ir, ir2 = r.inv(), r2.inv()
        g = [psir * X[0] * ir - psix * X[1] * ir2, psir * X[1] * ir + psix * X[0] * ir2, -(psix * k)]
        u = [-(X[1] * k), X[0] * k, one]
        cr = [u[1] * g[2] - u[2] * g[1], u[2] * g[0] - u[0] * g[2], u[0] * g[1] - u[1] * g[0]]
        iw = (one + r2 * (k * k % P)).inv()
        return [(cr[i] + u[i] * Ch) * iw for i in range(3)]

    # transversal: (r0 + rho(psi), 0, 0), psi = k0 (psi_h(r, xi=0) - psi_h(r0, 0))
    psi = Ser.var(0, n)
    hc0 = hc[0]
    def psih_of(d):
        return comp(ac, d) + (comp(hc, d) - Ser.const(hc0, n)) * delta
    lin1 = k0 * (A1c[0] + delta * H1c[0]) % P
    li = inv_mod(lin1)
    rr = Ser.const(0, n)
    for _ in range(n + 2):
        rr = rr + (psi - psih_of(rr) * k0) * li
    assert (psih_of(rr) * k0 - psi).is_zero()
    gamma = [one * r0 + rr, Ser.const(0, n), Ser.const(0, n)]
    X = list(gamma)
    for _ in range(n + 1):
        Bx = Bfield(X)
        X = [gamma[i] + Bx[i].integ(1) for i in range(3)]
    Bx = Bfield(X)
    assert all((X[i].d(1) - Bx[i]).is_zero(n - 1) for i in range(3)), 'flow failed'
    Xp = [X[i].d(0) for i in range(3)]; Xt = [X[i].d(1) for i in range(3)]
    u = [-(X[1] * (k * k0 % P)), X[0] * (k * k0 % P), one * k0]
    dot = lambda a, b: a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
    gpp, gps, gpt, gss, gst, gtt = dot(Xp, Xp), dot(Xp, u), dot(Xp, Xt), dot(u, u), dot(u, Xt), dot(Xt, Xt)
    det = gpp * (gss * gtt - gst * gst) - gps * (gps * gtt - gst * gpt) + gpt * (gps * gst - gss * gpt)
    assert (det - 1).is_zero(n - 1), 'det g != 1'
    E = gss * gtt - gst * gst; F = -(gps * gtt - gpt * gst)
    b, C, w = gtt, gst, gpt
    Pser = w.d(1) - b.d(0)
    assert C.d(1).is_zero(n - 2), 'C depends on t'
    ok = Pser.d(1).is_zero(n - 3)
    if verbose:
        print('force balance (p-prime independent of t):', ok, ' C0 =', int(C.a[0, 0]), ' b_t0 =', int(b.a[0, 1]),
              ' E_t0 =', int(E.a[0, 1]))
    assert ok, 'not an equilibrium (sign convention?)'
    zero = Ser.const(0, n)
    bg = {'E': E, 'E_p': E.d(0), 'E_s': zero, 'E_t': E.d(1), 'E_pp': E.d(0).d(0), 'E_ps': zero, 'E_pt': E.d(0).d(1),
          'E_ss': zero, 'E_st': zero, 'E_tt': E.d(1).d(1),
          'F': F, 'F_p': F.d(0), 'F_s': zero, 'F_t': F.d(1), 'F_pp': F.d(0).d(0), 'F_ps': zero, 'F_pt': F.d(0).d(1),
          'F_ss': zero, 'F_st': zero, 'F_tt': F.d(1).d(1),
          'b': b, 'b_p': b.d(0), 'b_t': b.d(1), 'b_pp': b.d(0).d(0), 'b_pt': b.d(0).d(1), 'b_tt': b.d(1).d(1),
          'w': w, 'w_p': w.d(0), 'C': C, 'C_p': C.d(0), 'C_pp': C.d(0).d(0), 'P': Pser, 'P_p': Pser.d(0)}
    return bg


if __name__ == '__main__':
    from rigid_rank import load_lin, build_matrix, rref_mod_p
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    lin_fun, keys = load_lin()
    seeds = {'H1': ('3/5', '7/5', '-11/10', 2, '1/3', '9/10', '4/7', '1', '1/2'),
             'H2': ('-4/3', '5/6', '2/3', 3, '1/5', '6/5', '-3/8', '2/3', '-1/4'),
             'H3 (generic phase)': ('3/5', '7/5', '-11/10', 2, '1/3', '9/10', '4/7', '1', '1/2', '1/3', '-2/5'),
             'H4 (generic phase)': ('-4/3', '5/6', '2/3', 3, '1/5', '6/5', '-3/8', '2/3', '-1/4', '-1/2', '3/7')}
    for nm, par in seeds.items():
        bg = None
        for sgn in (1, -1):
            try:
                bg = helical_seed(Nmax + 4, *par, sgn=sgn)
                print(nm, 'sign convention', sgn, 'accepted')
                break
            except AssertionError as e:
                print(nm, 'sign', sgn, 'rejected:', e)
        if bg is None:
            continue
        for NN in range(5, Nmax + 1):
            M, cols = build_matrix(bg, NN, lin_fun, keys)
            nc = len(cols)
            deg = np.array([sum(c) for c in cols] * 2)
            order = np.argsort(-deg, kind='stable')
            r, piv, _ = rref_mod_p(M[:, order].copy())
            free = sorted(set(range(2 * nc)) - set(piv))
            fd = deg[order][free]
            print(f'  helical seed {nm} N={NN}: kernel dim {2*nc - r}; projection dims K=0..N:', [int(np.sum(fd <= K)) for K in range(NN + 1)])
