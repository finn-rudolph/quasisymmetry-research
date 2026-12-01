"""
Second-order rigidity at stellarator-symmetric Killing jets (result.md, Theorem 7).   Exact over Q(i).

F = prolonged level<=4 constraints on the jet space J_m (as in rigidity_cert.py), J = dF at a symmetric Killing jet p.
The program proves, at the chosen jet:
  (1) rank J = dim J_m - 10;  ker J = T_p K (9 Killing directions: n_g = 0) + C v;
  (2) the involution sigma (stellarator symmetry at the axis point) preserves ker J; v_e := even part of v is a
      non-Killing kernel vector; the Killing tangent space splits 5 even + 4 odd;
  (3) [all jets except A; there nu0 = sqrt(tau0^2 - 4 beta^2) lies in Q(i)] v_e lies in the span of the tangent vectors of the
      (complexified) detuned-rotation family (parameters m0, tau', beta, delta) and of the even constants; on that
      9-dimensional space J has rank <= 3  (Lemma 7.2);
  (4) D^2F[k,k'] in Im J for Killing directions (check of the second-order machinery);
  (5) D^2F[v_e,k] in Im J for even Killing k;  rank 1 modulo Im J for odd Killing k;
  (6) c := class of D^2F[v_e,v_e] in coker J:   c = 0 for m = 11,   c != 0 for m >= 12.
D^2 F is computed from the exact gradients and Hessians of the four polynomials at p, phase covariance along the
helical solution, and power series in s for the first- and second-order variations of (K, g) defined by (L2).

Run:  python3 code/sym_rigidity.py m [A|B|C|D|E|H|T]      (default: 12 A; about half a minute each)
  A: K=1, tau0=1, Q0=i/5 (the jet of Section 7b, T4)      B: K=1, tau0=1, Q0=3i/10 (Omega=4/5)
  C: K=2, tau0=5/3, Q0=2i/3 (Omega=1), omF=-2/5, lGG=3/2   D: K=1, tau0=1, Q0=-2i/5 (Omega=3/5), omF=1/7, lGG=-1
  E: K=1, tau0=0, Q0=i/5: axisymmetric, up-down symmetric X-point circle (hyperbolic)   H: K=1, tau0=3/5, Q0=i/2 (hyperbolic helix)
  T: the complex Killing jet of Theorem 2 (K=Kb=1, tau0=0, Q0=-1/2, Qb0=1/2, hF=-1): closed axis, 'elliptic' over C
"""
import sys, io, time, contextlib
from fractions import Fraction as Fr
import level4
from level4 import cj, names
import rigidity_cert as rc
from rigidity_cert import GQ, IM, s_mul, s_exp, s_der, rank_exact

m = int(sys.argv[1]) if len(sys.argv) > 1 else 12
which = sys.argv[2] if len(sys.argv) > 2 else 'A'
JETS = {'A': (Fr(1), Fr(1), Fr(1, 5), Fr(3, 10), Fr(1, 2), None),
        'B': (Fr(1), Fr(1), Fr(3, 10), Fr(3, 10), Fr(1, 2), GQ(Fr(4, 5))),
        'C': (Fr(2), Fr(5, 3), Fr(2, 3), Fr(-2, 5), Fr(3, 2), GQ(1)),
        'D': (Fr(1), Fr(1), Fr(-2, 5), Fr(1, 7), Fr(-1), GQ(Fr(3, 5))),
        # hyperbolic axes (hF > 0): E axisymmetric, up-down symmetric X-point circle; H helical
        'E': (Fr(1), Fr(0), Fr(1, 5), Fr(3, 10), Fr(1, 2), GQ(0, Fr(2, 5))),
        'H': (Fr(1), Fr(3, 5), Fr(1, 2), Fr(-1, 3), Fr(2), GQ(0, Fr(4, 5))),
        # complex symmetric Killing jet with closed axis and hF = -1 < 0: the solution of Theorem 2 (beta = i/2, Q Qb < 0)
        'T': (Fr(1), Fr(0), GQ(0, Fr(1, 2)), Fr(3, 2), Fr(3, 4), GQ(1))}
kap0, tau0, beta, omF0, lGG0, Omega = JETS[which]
free0 = {'hFFF': Fr(1, 3), 'lFF': Fr(-1, 7), 'lFG': Fr(0), 'lGG': lGG0}
beta = beta if isinstance(beta, GQ) else GQ(beta)      # complex beta: formal conjugates, Qb0 = -i beta (not conj(Q0))
real_jet = beta.b == 0
Q0 = IM * beta; Qb0 = GQ(0) - IM * beta; K = GQ(kap0)
hF0 = (4 * beta * beta - GQ(tau0 * tau0))
assert hF0.b == 0
print("axis type: %s (hF = %s)%s" % ("elliptic" if hF0.a < 0 else "hyperbolic", hF0.a, "" if real_jet else "   [complex jet: Q0*Qb0 = %s]" % (Q0 * Qb0)))
t0 = time.time()
with contextlib.redirect_stdout(io.StringIO()):
    rc.main(m, tau0=tau0, Q0=Q0, K=K, cx=dict(Kb=K, Qb0=Qb0, consts=None, omF=omF0, omG=Fr(0), free=free0))
env = rc.main.last['env']
cols_ref = rc.main.last['cols']
n = m + 1
d = level4.compute(3, verbose=False)
cons = [('C3', d['C3'], 2), ('w11', d['w11'], 3), ('e03', d['e03'], 4), ('e03c', cj(d['e03']), 4), ('e12', d['e12'], 4), ('e12c', cj(d['e12']), 4)]
wt = {'K0': 1, 'Kb0': -1, 'g0': 1, 'gb0': -1, 'u0': -1, 'ub0': 1}


def weight(v):
    if v in wt:
        return wt[v]
    base, j = level4.split(v)
    return {'Q': 2, 'Qb': -2}.get(base, 0)


def poly_weight(p):
    return {sum(weight(v) * e for v, e in mono) for mono in p.d}.pop()


G2 = ['K0', 'Kb0', 'g0', 'gb0', 'u0', 'ub0'] + [f'Q{j}' for j in range(5)] + [f'Qb{j}' for j in range(5)] + list(names)
gi = {v: k for k, v in enumerate(G2)}


def grad_hess(p):
    """exact gradient and Hessian w.r.t. G2 (u0, ub0 treated as independent variables)"""
    ng = len(G2)
    gr = [GQ(0)] * ng
    hs = {}
    for mono, c in p.d.items():
        vals = [(IM if v == 'I' else env[v]) for v, e in mono]
        idx = [gi.get(v) for v, e in mono]
        for a, (va, ea) in enumerate(mono):
            if idx[a] is None:
                continue
            # first derivative
            t = GQ(c * ea) * (vals[a] ** (ea - 1))
            for b, (vb, eb) in enumerate(mono):
                if b != a:
                    t = t * (vals[b] ** eb)
            gr[idx[a]] = gr[idx[a]] + t
            # second derivatives
            for b, (vb, eb) in enumerate(mono):
                if idx[b] is None or b < a:
                    continue
                if b == a:
                    if ea < 2:
                        continue
                    t2 = GQ(c * ea * (ea - 1)) * (vals[a] ** (ea - 2))
                    for c2, (vc, ec) in enumerate(mono):
                        if c2 != a:
                            t2 = t2 * (vals[c2] ** ec)
                    key = (idx[a], idx[a])
                    hs[key] = hs.get(key, GQ(0)) + t2
                else:
                    t2 = GQ(c * ea * eb) * (vals[a] ** (ea - 1)) * (vals[b] ** (eb - 1))
                    for c2, (vc, ec) in enumerate(mono):
                        if c2 != a and c2 != b:
                            t2 = t2 * (vals[c2] ** ec)
                    key = (min(idx[a], idx[b]), max(idx[a], idx[b]))
                    hs[key] = hs.get(key, GQ(0)) + t2
    return gr, hs


GH = {nm: grad_hess(p) for nm, p, _ in cons}
W = {nm: poly_weight(p) for nm, p, _ in cons}
E = {k: s_exp(k, tau0, n) for k in range(-12, 13)}
Kv, Kbv, gv, gbv = env['K0'], env['Kb0'], env['g0'], env['gb0']
Q0v, Qb0v, hFv = env['Q0'], env['Qb0'], env['hF']
K0s = [Kv * x for x in E[1]]; Kb0s = [Kbv * x for x in E[-1]]
g0s = [gv * x for x in E[1]]; gb0s = [gbv * x for x in E[-1]]
Q0s = [Q0v * x for x in E[2]]; Qb0s = [Qb0v * x for x in E[-2]]
u0s = [Kv.inv() * x for x in E[-1]]; ub0s = [Kbv.inv() * x for x in E[1]]
zero = [GQ(0)] * n
ncols = 2 * m + 14


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def scal(c, a):
    return [c * x for x in a]


def integrate(rhs):
    out = [GQ(0)]
    for k in range(n - 1):
        out.append(rhs[k] / (k + 1))
    return out


def solve_lin(src_K, src_Kb, src_g, src_gb, init):
    """power series solution of  K' = g - 2 Q0 Kb + src_K,  Kb' = gb - 2 Qb0 K + src_Kb,
       g' = hF K - 2 Q0 gb + src_g,  gb' = hF Kb - 2 Qb0 g + src_gb,  with initial values init"""
    a = [[init[0]], [init[1]], [init[2]], [init[3]]]
    for k in range(n - 1):
        cur = [x + [GQ(0)] * (k + 1 - len(x)) for x in a]
        r1 = cur[2][k] - 2 * s_mul(Q0s, cur[1], k + 1)[k] + src_K[k]
        r2 = cur[3][k] - 2 * s_mul(Qb0s, cur[0], k + 1)[k] + src_Kb[k]
        r3 = hFv * cur[0][k] - 2 * s_mul(Q0s, cur[3], k + 1)[k] + src_g[k]
        r4 = hFv * cur[1][k] - 2 * s_mul(Qb0s, cur[2], k + 1)[k] + src_gb[k]
        for lst, r in zip(a, (r1, r2, r3, r4)):
            lst.append(r / (k + 1))
    return a


class Var1:
    """first-order variation defined by a tangent vector x in J_m (column ordering of rigidity_cert)"""
    def __init__(self, x):
        self.x = x
        fact = [1]
        for k in range(1, n + 1):
            fact.append(fact[-1] * k)
        self.dQ = [x[4 + 2 * k] / fact[k] for k in range(n)]
        self.dQb = [x[5 + 2 * k] / fact[k] for k in range(n)]
        self.dc = {cn: x[4 + 2 * n + i] for i, cn in enumerate(names)}
        dhF = self.dc['hF']
        srcK = scal(GQ(-2), s_mul(Kb0s, self.dQ, n)); srcKb = scal(GQ(-2), s_mul(K0s, self.dQb, n))
        srcg = add(scal(dhF, K0s), scal(GQ(-2), s_mul(gb0s, self.dQ, n)))
        srcgb = add(scal(dhF, Kb0s), scal(GQ(-2), s_mul(g0s, self.dQb, n)))
        self.K, self.Kb, self.g, self.gb = solve_lin(srcK, srcKb, srcg, srcgb, (x[0], x[1], x[2], x[3]))
        self.u = scal(GQ(-1), s_mul(s_mul(u0s, u0s, n), self.K, n))
        self.ub = scal(GQ(-1), s_mul(s_mul(ub0s, ub0s, n), self.Kb, n))
        self.ser = {'K0': self.K, 'Kb0': self.Kb, 'g0': self.g, 'gb0': self.gb, 'u0': self.u, 'ub0': self.ub}
        q, qb = self.dQ, self.dQb
        for j in range(5):
            self.ser[f'Q{j}'] = q + [GQ(0)] * (n - len(q)); self.ser[f'Qb{j}'] = qb + [GQ(0)] * (n - len(qb))
            q = s_der(q); qb = s_der(qb)
        for cn in names:
            self.ser[cn] = [self.dc[cn]] + [GQ(0)] * (n - 1)


def lin_rows(v1):
    """D F[x]: Taylor coefficients of the linearised constraints"""
    out = []
    for nm, p, r in cons:
        gr, _ = GH[nm]
        tot = [GQ(0)] * n
        for v in G2:
            cf = gr[gi[v]]
            if cf.is_zero():
                continue
            tot = add(tot, scal(cf, s_mul(E[W[nm] - weight(v)], v1.ser[v], n)))
        out += tot[:m - r + 1]
    return out


def second(v1a, v1b):
    """D^2 F[x, x'] (symmetric bilinear second derivative)"""
    # second-order part of (K, g): sources from the bilinear terms of (L2)
    sK = scal(GQ(-2), add(s_mul(v1a.Kb, v1b.dQ, n), s_mul(v1b.Kb, v1a.dQ, n)))
    sKb = scal(GQ(-2), add(s_mul(v1a.K, v1b.dQb, n), s_mul(v1b.K, v1a.dQb, n)))
    sg = add(add(scal(v1a.dc['hF'], v1b.K), scal(v1b.dc['hF'], v1a.K)),
             scal(GQ(-2), add(s_mul(v1a.gb, v1b.dQ, n), s_mul(v1b.gb, v1a.dQ, n))))
    sgb = add(add(scal(v1a.dc['hF'], v1b.Kb), scal(v1b.dc['hF'], v1a.Kb)),
              scal(GQ(-2), add(s_mul(v1a.g, v1b.dQb, n), s_mul(v1b.g, v1a.dQb, n))))
    K2, Kb2, g2, gb2 = solve_lin(sK, sKb, sg, sgb, (GQ(0), GQ(0), GQ(0), GQ(0)))
    u02 = s_mul(u0s, u0s, n); u03 = s_mul(u02, u0s, n)
    ub02 = s_mul(ub0s, ub0s, n); ub03 = s_mul(ub02, ub0s, n)
    u2 = add(scal(GQ(-1), s_mul(u02, K2, n)), scal(GQ(2), s_mul(u03, s_mul(v1a.K, v1b.K, n), n)))
    ub2 = add(scal(GQ(-1), s_mul(ub02, Kb2, n)), scal(GQ(2), s_mul(ub03, s_mul(v1a.Kb, v1b.Kb, n), n)))
    sec = {'K0': K2, 'Kb0': Kb2, 'g0': g2, 'gb0': gb2, 'u0': u2, 'ub0': ub2}
    out = []
    for nm, p, r in cons:
        gr, hs = GH[nm]
        tot = [GQ(0)] * n
        for v, ser in sec.items():
            cf = gr[gi[v]]
            if not cf.is_zero():
                tot = add(tot, scal(cf, s_mul(E[W[nm] - weight(v)], ser, n)))
        for (i, j), hv in hs.items():
            if hv.is_zero():
                continue
            va, vb = G2[i], G2[j]
            ph = E[W[nm] - weight(va) - weight(vb)]
            if i == j:
                prod = s_mul(v1a.ser[va], v1b.ser[va], n)
                tot = add(tot, scal(hv, s_mul(ph, prod, n)))
            else:
                prod = add(s_mul(v1a.ser[va], v1b.ser[vb], n), s_mul(v1a.ser[vb], v1b.ser[va], n))
                tot = add(tot, scal(hv, s_mul(ph, prod, n)))
        out += tot[:m - r + 1]
    return out


# ---------------- 1. Jacobian (cross-check with rigidity_cert) and exact kernel
unit = lambda c: [GQ(1) if k == c else GQ(0) for k in range(ncols)]
cols = [lin_rows(Var1(unit(c))) for c in range(ncols)]
assert all(all((a - b).is_zero() for a, b in zip(cols[c], cols_ref[c])) for c in range(ncols)), "Jacobian mismatch"
nrow = len(cols[0])
Jrows = [[cols[c][r] for c in range(ncols)] for r in range(nrow)]
rkJ = rank_exact(Jrows)
# ---------------- 0. parity of the four polynomials under sigma, and the Killing family near p
def sigma_poly(q):
    """q o sigma, where sigma: K <-> Kb, g -> -gb, gb -> -g, Q_j -> (-1)^(j+1) Qb_j (and back), omG -> -omG, lFG -> -lFG"""
    out = {}
    for mono, c in q.d.items():
        sg = 1; new = {}
        for vname, e in mono:
            if vname in ('K0', 'Kb0'):
                w = 'Kb0' if vname == 'K0' else 'K0'
            elif vname in ('u0', 'ub0'):
                w = 'ub0' if vname == 'u0' else 'u0'
            elif vname in ('g0', 'gb0'):
                w = 'gb0' if vname == 'g0' else 'g0'
                if e % 2:
                    sg = -sg
            elif vname in ('omG', 'lFG'):
                w = vname
                if e % 2:
                    sg = -sg
            elif vname[0] == 'Q':
                base, j = level4.split(vname)
                w = ('Qb' if base == 'Q' else 'Q') + str(j)
                if (j + 1) % 2 and e % 2:
                    sg = -sg
            else:
                w = vname
            new[w] = e
        key = tuple(sorted(new.items()))
        out[key] = out.get(key, 0) + sg * c
    return {k: c for k, c in out.items() if c != 0}
def same(a, b, sign):
    return a == {k: sign * c for k, c in b.items()}
par = {}
for nm, q in (('C3', d['C3']), ('w11', d['w11'])):
    sq = sigma_poly(q)
    par[nm] = 1 if same(sq, q.d, 1) else (-1 if same(sq, q.d, -1) else None)
for nm, q in (('e03', d['e03']), ('e12', d['e12'])):
    sq = sigma_poly(q); qc = cj(q).d
    par[nm] = 1 if same(sq, qc, 1) else (-1 if same(sq, qc, -1) else None)
print("(0) parity: C3 o sigma = %+d C3,  w11 o sigma = %+d w11,  e03 o sigma = %+d conj(e03),  e12 o sigma = %+d conj(e12)" % (
    par['C3'], par['w11'], par['e03'], par['e12']))
assert None not in par.values()
import dalg
if real_jet:
    envx = dict(env); envx['cval'] = rc.ev(d['c'], env); envx['oval'] = rc.ev(d['O'], env)
    _, r3 = rc.solve_affine_real([d['c'] - dalg.P.var('cval'), d['C3']], {k: v for k, v in envx.items() if k not in ('omF', 'omG', 'hFF')},
                                 ['omF', 'omG', 'hFF'], {})
    _, r4 = rc.solve_affine_real([d['O'] - dalg.P.var('oval'), d['w11'], d['e03'], d['e12']],
                                 {k: v for k, v in envx.items() if k not in ('hFFF', 'lFF', 'lFG', 'lGG')},
                                 ['hFFF', 'lFF', 'lFG', 'lGG'], {'hFFF': 0, 'lFF': 0, 'lFG': 0, 'lGG': 0})
    print("    Killing family near p: constants determined by (C0, O0): ranks %d (of 3), %d (of 4)  => K_m is a 9-dimensional manifold near p" % (r3, r4))
    assert r3 == 3 and r4 == 4
# the same over C (formal conjugates independent): coefficient matrices of the affine systems for the constants
def rank_affine(polys, unknowns):
    return rank_exact([[rc.ev(q.coeff(nm, 1), env) for nm in unknowns] for q in polys])
r3c = rank_affine([d['c'], cj(d['c']), d['C3']], ['omF', 'omG', 'hFF'])
r4c = rank_affine([d['O'], cj(d['O']), d['w11'], d['e03'], cj(d['e03']), d['e12'], cj(d['e12'])], ['hFFF', 'lFF', 'lFG', 'lGG'])
print("    the same over C: ranks %d (of 3), %d (of 4)  => the complexified Killing family is a 9-dimensional complex manifold near p" % (r3c, r4c))
assert r3c == 3 and r4c == 4
print("jet %s: K=%s tau0=%s Q0=%s hF=%s omF=%s; solved constants: hFF=%s hFFF=%s lFF=%s; free: lGG=%s, omG=lFG=0" % (
    which, K, tau0, Q0, env['hF'], env['omF'], env['hFF'], env['hFFF'], env['lFF'], env['lGG']))
assert env['omG'].is_zero() and env['lFG'].is_zero()
print("(1) m=%d: Jacobian %dx%d (reproduces rigidity_cert); rank %d = dim - %d   [%.0fs]" % (m, nrow, ncols, rkJ, ncols - rkJ, time.time() - t0), flush=True)
assert ncols - rkJ == 10
Mx = [r[:] for r in Jrows]; piv = []; r0 = 0
for c in range(ncols):
    pr = next((r for r in range(r0, nrow) if not Mx[r][c].is_zero()), None)
    if pr is None:
        continue
    Mx[r0], Mx[pr] = Mx[pr], Mx[r0]
    inv = Mx[r0][c].inv(); Mx[r0] = [x * inv for x in Mx[r0]]
    for r in range(nrow):
        if r != r0 and not Mx[r][c].is_zero():
            f = Mx[r][c]; Mx[r] = [x - f * y for x, y in zip(Mx[r], Mx[r0])]
    piv.append(c); r0 += 1
free = [c for c in range(ncols) if c not in piv]
ker = []
for fc in free:
    v = [GQ(0)] * ncols; v[fc] = GQ(1)
    for i, c in enumerate(piv):
        v[c] = GQ(0) - Mx[i][fc]
    ker.append(v)
assert len(ker) == 10
# ---------------- 2. split the kernel: Killing tangent = { n_g = 0 }, n_g := dg - [i tau0 dK + i K dtau + 2 Q0 dKb + 2 Kb dQ0]
def n_g(x):
    dK, dKb, dg, dQ0, dQ1 = x[0], x[1], x[2], x[4], x[6]
    dtau = (dQ1 - GQ(0, 2 * tau0) * dQ0) / (GQ(0, 2) * Q0v)
    return dg - (GQ(0, tau0) * dK + IM * Kv * dtau + 2 * Q0v * dKb + 2 * Kbv * dQ0)
ng = [n_g(x) for x in ker]
iv = next(i for i, c in enumerate(ng) if not c.is_zero())
v = scal(ng[iv].inv(), ker[iv])
kill = [add(x, scal(GQ(0) - ng[i], v)) for i, x in enumerate(ker) if i != iv]
assert all(n_g(k).is_zero() for k in kill) and len(kill) == 9
print("    kernel: 10 = 9 (n_g = 0: Killing tangent) + 1", flush=True)
# ---------------- 2b. parity: the involution sigma on tangent vectors (stellarator symmetry at the axis point)
def sigma(x):
    y = list(x)
    y[0], y[1] = x[1], x[0]
    y[2], y[3] = GQ(0) - x[3], GQ(0) - x[2]
    for j in range(n):
        sg = 1 if (j + 1) % 2 == 0 else -1
        y[4 + 2 * j], y[5 + 2 * j] = GQ(sg) * x[5 + 2 * j], GQ(sg) * x[4 + 2 * j]
    for i, cn in enumerate(names):
        if cn in ('omG', 'lFG'):
            y[4 + 2 * n + i] = GQ(0) - x[4 + 2 * n + i]
    return y
def is_zero_vec(w):
    return all(c.is_zero() for c in w)
def rank_of(vecs):
    return rank_exact([list(r) for r in zip(*vecs)]) if vecs else 0
def basis_of(vecs):
    out = []
    for w in vecs:
        if not is_zero_vec(w) and rank_of(out + [w]) == len(out) + 1:
            out.append(w)
    return out
half = GQ(Fr(1, 2))
sv = sigma(v)
assert is_zero_vec(lin_rows(Var1(sv))), "sigma does not preserve the kernel"
ve = scal(half, add(v, sv))
assert not n_g(ve).is_zero()
ve = scal(n_g(ve).inv(), ve)
assert is_zero_vec(lin_rows(Var1(ve)))
assert is_zero_vec(add(ve, scal(GQ(-1), sigma(ve))))
kill_e = basis_of([scal(half, add(k, sigma(k))) for k in kill])
kill_o = basis_of([scal(half, add(k, scal(GQ(-1), sigma(k)))) for k in kill])
print("(2) sigma preserves ker J; v_e = even part of v is in ker J, not Killing (n_g = 1); Killing tangent = %d even + %d odd" % (len(kill_e), len(kill_o)), flush=True)
assert len(kill_e) == 5 and len(kill_o) == 4
# ---------------- 2c. the detuned-rotation family (Lemma 7.2), when Omega is rational
if Omega is not None:
    # complexified family (Lemma 7.2): parameters m0, tau', beta, delta; nu0^2 = tau'^2 - 4 beta^2 (nu0 in Q(i))
    nu0 = Omega
    assert (nu0 * nu0 - (GQ(tau0 * tau0) - 4 * beta * beta)).is_zero()
    gt, gb_ = GQ(tau0), beta
    r0 = (2 * gb_) / (gt + nu0)
    m0 = GQ(kap0) / (GQ(1) - r0)
    r_t, nu_t, nu_b = GQ(0) - r0 / nu0, gt / nu0, GQ(0) - (4 * gb_) / nu0
    r_b = r0 / gb_ + (2 * r0 * r0) / nu0
    one = GQ(1)
    assert (m0 * (one - r0) - env['K0']).is_zero() and (IM * nu0 * m0 * (one + r0) - env['g0']).is_zero()
    def tvec(dK, dg, dQ, dhF):
        """sigma-even tangent vector: (dK, dKb, dg, dgb) = (dK, dK, dg, -dg), dQb_j = (-1)^(j+1) dQ_j"""
        x = [GQ(0)] * ncols
        x[0] = dK; x[1] = dK; x[2] = dg; x[3] = GQ(0) - dg
        for j in range(n):
            x[4 + 2 * j] = dQ[j]; x[5 + 2 * j] = GQ(1 if (j + 1) % 2 == 0 else -1) * dQ[j]
        x[4 + 2 * n + names.index('hF')] = dhF
        return x
    zQ = [GQ(0)] * n
    # K(0) = m0 (1 - r0),  g(0) = i (nu0 - delta) m0 (1 + r0),  Q_j(0) = i beta (2 i tau')^j,  hF = -(nu0 - delta)^2
    t_m0 = tvec(one - r0, IM * nu0 * (one + r0), zQ, GQ(0))
    t_de = tvec(GQ(0), GQ(0) - IM * m0 * (one + r0), zQ, 2 * nu0)
    t_tau = tvec(GQ(0) - m0 * r_t, IM * m0 * (nu_t * (one + r0) + nu0 * r_t),
                 [GQ(0)] + [IM * gb_ * GQ(0, 2) * j * (GQ(0, 2 * tau0) ** (j - 1)) for j in range(1, n)], GQ(0) - 2 * nu0 * nu_t)
    t_beta = tvec(GQ(0) - m0 * r_b, IM * m0 * (nu_b * (one + r0) + nu0 * r_b),
                  [IM * (GQ(0, 2 * tau0) ** j) for j in range(n)], GQ(0) - 2 * nu0 * nu_b)
    tc = []
    for cn in ('hFF', 'omF', 'hFFF', 'lFF', 'lGG'):
        x = [GQ(0)] * ncols; x[4 + 2 * n + names.index(cn)] = GQ(1); tc.append(x)
    Tdet = [t_m0, t_de, t_tau, t_beta] + tc
    assert rank_of(Tdet) == 9
    assert rank_of(Tdet + kill_e) == 9, "even Killing directions not in T_det"
    assert rank_of(Tdet + [ve]) == 9, "v_e not in T_det"
    rkT = rank_of([lin_rows(Var1(x)) for x in Tdet])
    print("(3) detuned family: dim T_det = 9, contains the 5 even Killing directions and v_e; rank of J on T_det = %d (Lemma 7.2: <= 3)" % rkT, flush=True)
    assert rkT == 3
else:
    print("(3) skipped (nu0 not in Q(i) at this jet)")
V1v = Var1(ve)
V1e = [Var1(k) for k in kill_e]
V1o = [Var1(k) for k in kill_o]
def in_image(vecs):
    aug = [Jrows[r] + [w[r] for w in vecs] for r in range(nrow)]
    return rank_exact(aug) - rkJ
# ---------------- 3. check: beta(k, k') = 0 for Killing directions
chk = [second(V1e[0], V1e[1]), second(V1e[2], V1o[2]), second(V1o[3], V1o[0]), second(V1e[4], V1e[4]), second(V1o[1], V1o[1])]
dchk = in_image(chk)
print("(4) D^2F[k,k'] in Im J for 5 pairs of Killing directions: extra rank %d (must be 0)   [%.0fs]" % (dchk, time.time() - t0), flush=True)
assert dchk == 0
# ---------------- 4. second-order terms
Bve = [second(V1v, vk) for vk in V1e]
Bvo = [second(V1v, vk) for vk in V1o]
Bvv = second(V1v, V1v)
r_e = in_image(Bve)
r_o = in_image(Bvo)
r_vv = in_image([Bvv])
r_all = in_image(Bvo + [Bvv])
print("(5) rank modulo Im J of { D^2F[v_e,k] : k even Killing } = %d;   of { D^2F[v_e,k] : k odd Killing } = %d" % (r_e, r_o))
print("(6) D^2F[v_e,v_e] is %s;   rank modulo Im J of { D^2F[v_e,k_odd] } + D^2F[v_e,v_e] = %d   [%.0fs]" % (
    "NOT in Im J:  c != 0" if r_vv else "in Im J:  c = 0", r_all, time.time() - t0))
