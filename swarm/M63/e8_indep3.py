"""M63 e8: independent check of the THIRD-generation column X0 of the invariant stage-10 system, exact over Q at
random rational points (parameters h, g, s; invariant background jet through level 4 with random kernel coordinates).
No code of M16/M21/M40; sympy for the polynomial algebra, python-flint fmpq for the linear solve.

X0 has the level-7 part F7 = (2h+s) g(Im z^7) - s s(Re z^7); its level-8 and level-9 parts are found by solving the
linearised equations of levels 8 and 9 together (the solution is unique modulo G, SH, SB, K and the level-9 kernel).
Checked on D Psi_6[X0] (NOTES.md item 5; the listed quantities do not depend on that freedom):
   no coefficient at z^4, z^5 and at non-invariant monomials;  [x^3 z^3] = 2240 h s,  [x y^2 z^3] = -6720 h s;
   [x^3 y z^2] + [x y^3 z^2] = 26880 h s (h + 2s);
   l5o := [x^3y^2z] + 2[xy^4z] - 2(h+2s)([x^3yz^2] - [xy^3z^2])  equals  Omega  with
   Omega = -13440 h [x^2]u_y - 20160 h [xy]u_x + 53760 s [x^2y]chi + q (134400h^2 + 134400hs - 107520s^2)
           + 967680h^3s - 436800h^2gs + 322560h^2s^2 - 430080hgs^2 - 967680hs^3 - 40320hs + 3360gs,   q = 2[x^2]u_z.
usage: swarm/sw run M63 swarm/M63/e8_indep3.py [npoints] [seed]
Last updated 2026-11-21 by M63 (Claude Fable 5.2)
"""
import sys, time, random
import sympy as sp
from flint import fmpq_mat, fmpq

npts = int(sys.argv[1]) if len(sys.argv) > 1 else 3
rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
t0 = time.time()
x, y, z = sp.symbols('x y z', real=True)
V = (x, y, z)


def grad(f):
    return [sp.diff(f, v) for v in V]


def lap(f):
    return sum(sp.diff(f, v, 2) for v in V)


def dotv(a, b):
    return sum(ai * bi for ai, bi in zip(a, b))


def adv(a, b):
    return [sum(a[j] * sp.diff(b[i], V[j]) for j in range(3)) for i in range(3)]


def cdict(expr):
    return {m: c for m, c in sp.Poly(sp.expand(expr), x, y, z).terms() if c != 0}


def mons(d):
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)]


def mono(m):
    return x ** m[0] * y ** m[1] * z ** m[2]


def rq():
    return sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 5))


zeta = x + sp.I * y
Re = {n: sp.expand(sp.re(sp.expand(zeta ** n))) for n in range(1, 10)}
Im = {n: sp.expand(sp.im(sp.expand(zeta ** n))) for n in range(1, 10)}


def solve_level(n, chib, ub, parity_ok=True):
    """general invariant level-n part (chi_n, u_(n-1)) over the given lower jet; random kernel coordinates"""
    mc = [m for m in mons(n) if (m[1] + m[2]) % 2 == 1]
    mo = [m for m in mons(n - 1) if (m[1] + m[2]) % 2 == 1]
    me = [m for m in mons(n - 1) if (m[1] + m[2]) % 2 == 0]
    sa = sp.symbols('a0:%d' % len(mc), real=True)
    sb = sp.symbols('b0:%d' % (len(mo) + 2 * len(me)), real=True)
    chin = sum(c * mono(m) for c, m in zip(sa, mc))
    un = [sum(c * mono(m) for c, m in zip(sb[:len(mo)], mo)),
          sum(c * mono(m) for c, m in zip(sb[len(mo):len(mo) + len(me)], me)),
          sum(c * mono(m) for c, m in zip(sb[len(mo) + len(me):], me))]
    chi = chib + chin
    u = [ub[i] + un[i] for i in range(3)]
    B = grad(chi)
    eqs = list(cdict(lap(chin)).values())
    eqs += [c for m, c in cdict(sum(sp.diff(u[i], V[i]) for i in range(3))).items() if sum(m) == n - 2]
    br = [a_ - b_ for a_, b_ in zip(adv(u, B), adv(B, u))]
    for i in range(3):
        eqs += [c for m, c in cdict(br[i]).items() if sum(m) == n - 2]
    eqs += [c for m, c in cdict(dotv(u, B)).items() if sum(m) == n - 1]
    unk = list(sa) + list(sb)
    sol = sp.solve(eqs, unk, dict=True)
    assert sol, 'level %d not solvable' % n
    sol = sol[0]
    freep = [v for v in unk if v not in sol]
    vals = {v: rq() for v in freep}
    full = {v: sp.sympify(sol.get(v, v)).subs(vals) for v in unk}
    return sp.expand(chi.subs(full)), [sp.expand(c.subs(full)) for c in u], len(freep)


allok = True
for trial in range(npts):
    h, g, s = rq(), rq(), rq()
    while h == 0 or g == 0 or s == 0:
        h, g, s = rq(), rq(), rq()
    u12 = h - g / 2
    u21 = 2 * s - h + g / 2
    chib = z + h * x * y + x * z
    ub = [u12 * y + z, u21 * x, 1 - x]
    chib, ub, n3 = solve_level(3, chib, ub)
    chib, ub, n4 = solve_level(4, chib, ub)
    Bb = grad(chib)
    # the background satisfies every equation of level <= 4
    chk = [lap(chib), sum(sp.diff(ub[i], V[i]) for i in range(3))]
    chk += [a_ - b_ for a_, b_ in zip(adv(ub, Bb), adv(Bb, ub))]
    assert all(sum(m) > 2 for e in chk for m in cdict(e)), 'background: div / bracket'
    assert all(sum(m) > 3 for m in cdict(dotv(ub, Bb) - 1)), 'background: dot'
    qv = 2 * sp.Poly(ub[2], x, y, z).coeff_monomial(x ** 2)

    def Lop(dchi, du):
        dB = grad(dchi)
        br = [sp.expand(a_ - b_ + c_ - d_) for a_, b_, c_, d_ in zip(adv(ub, dB), adv(dB, ub), adv(du, Bb), adv(Bb, du))]
        return dict(lap=sp.expand(lap(dchi)), div=sp.expand(sum(sp.diff(du[i], V[i]) for i in range(3))),
                    br0=br[0], br1=br[1], br2=br[2], dot=sp.expand(dotv(du, Bb) + dotv(ub, dB)))

    DEG = {8: dict(lap=6, div=6, br0=6, br1=6, br2=6, dot=7), 9: dict(lap=7, div=7, br0=7, br1=7, br2=7, dot=8)}

    def rows_of(res, levels):
        out = {}
        for nm, e in res.items():
            for m, c in cdict(e).items():
                for lv in levels:
                    if sum(m) == DEG[lv][nm]:
                        out[(nm, lv, m)] = c
        return out

    unk = [('X8', m) for m in mons(8)] + [('w8_%d' % i, m) for i in range(3) for m in mons(7)] \
        + [('X9', m) for m in mons(9)] + [('w9_%d' % i, m) for i in range(3) for m in mons(8)]
    Z3 = [sp.Integer(0)] * 3
    entries = {}
    rowix = {}
    for j, (nm, m) in enumerate(unk):
        if nm[0] == 'X':
            res = Lop(mono(m), Z3)
        else:
            du = list(Z3); du[int(nm[-1])] = mono(m)
            res = Lop(sp.Integer(0), du)
        lv = (8, 9) if nm[1] == '8' else (9,)
        for key, c in rows_of(res, lv).items():
            i = rowix.setdefault(key, len(rowix))
            entries[(i, j)] = c
    f7 = (2 * h + s) * Im[7]
    w7 = [-s * sp.diff(Re[7], y), s * sp.diff(Re[7], x), sp.Integer(0)]
    res7 = Lop(f7, w7)
    assert not rows_of(res7, ()), 'internal'
    # F7 lies in the level-7 symbol kernel: nothing of degree 5 (6 for dot)
    assert all(sum(m) > (6 if nm == 'dot' else 5) for nm, e in res7.items() for m in cdict(e)), 'F7 not in the symbol kernel'
    rhs = {}
    for key, c in rows_of(res7, (8, 9)).items():
        i = rowix.setdefault(key, len(rowix))
        rhs[i] = -c
    nr, nc = len(rowix), len(unk)
    ent = [fmpq(0)] * (nr * (nc + 1))
    for (i, j), c in entries.items():
        c = sp.Rational(c)
        ent[i * (nc + 1) + j] = fmpq(int(c.p), int(c.q))
    for i, c in rhs.items():
        c = sp.Rational(c)
        ent[i * (nc + 1) + nc] = fmpq(int(c.p), int(c.q))
    R, rk = fmpq_mat(nr, nc + 1, ent).rref()
    solv = [sp.Integer(0)] * nc
    consistent = True
    for i in range(rk):
        j = next(j for j in range(nc + 1) if R[i, j] != 0)
        if j == nc:
            consistent = False
            break
        v = R[i, nc]
        solv[j] = sp.Rational(int(v.p), int(v.q))
    if not consistent:
        print('point %d: (h,g,s) = (%s,%s,%s): levels 8, 9 NOT solvable for F7' % (trial, h, g, s))
        allok = False
        continue
    dchi = f7
    du = list(w7)
    for (nm, m), v in zip(unk, solv):
        if v != 0:
            if nm[0] == 'X':
                dchi = dchi + v * mono(m)
            else:
                du[int(nm[-1])] = du[int(nm[-1])] + v * mono(m)
    # verify levels 8 and 9 of the linearised system directly
    resv = Lop(dchi, du)
    assert not rows_of(resv, (8, 9)), 'linearised equations of levels 8, 9 violated'
    F = dotv(Bb, Bb)
    dF = 2 * dotv(Bb, grad(dchi))
    expr = sp.expand(dotv(du, grad(F)) + dotv(ub, grad(dF)))
    deg8 = sum(c * mono(m) for m, c in cdict(expr).items() if sum(m) == 8)
    col = cdict(lap(deg8))
    inv_m = [m for m in mons(6) if m[0] % 2 == 1 and (m[1] + m[2]) % 2 == 1]
    c = lambda m: col.get(m, 0)
    Om = (-13440 * h * sp.Poly(ub[1], x, y, z).coeff_monomial(x ** 2) - 20160 * h * sp.Poly(ub[0], x, y, z).coeff_monomial(x * y)
          + 53760 * s * sp.Poly(chib, x, y, z).coeff_monomial(x ** 2 * y)
          + qv * (134400 * h ** 2 + 134400 * h * s - 107520 * s ** 2)
          + 967680 * h ** 3 * s - 436800 * h ** 2 * g * s + 322560 * h ** 2 * s ** 2 - 430080 * h * g * s ** 2
          - 967680 * h * s ** 3 - 40320 * h * s + 3360 * g * s)
    l5o = c((3, 2, 1)) + 2 * c((1, 4, 1)) - 2 * (h + 2 * s) * (c((3, 1, 2)) - c((1, 3, 2)))
    tests = {
        'non-invariant monomials zero': all(m in inv_m for m in col),
        'z^4, z^5 zero': c((1, 1, 4)) == 0 and c((1, 0, 5)) == 0,
        '[x^3z^3] = 2240hs': c((3, 0, 3)) == 2240 * h * s,
        '[xy^2z^3] = -6720hs': c((1, 2, 3)) == -6720 * h * s,
        'z^2 sum = 26880hs(h+2s)': c((3, 1, 2)) + c((1, 3, 2)) == 26880 * h * s * (h + 2 * s),
        'l5o = Omega': sp.simplify(l5o - Om) == 0,
    }
    allok &= all(tests.values())
    print('point %d: (h,g,s) = (%s,%s,%s), q = %s; kernel dims used: level 3: %d, level 4: %d; system %d x %d, rank %d; %s (%.1fs)'
          % (trial, h, g, s, qv, n3, n4, nr, nc, rk, '; '.join('%s: %s' % kv for kv in tests.items()), time.time() - t0),
          flush=True)
print('ALL CHECKS PASS' if allok else 'SOME CHECK FAILED')
