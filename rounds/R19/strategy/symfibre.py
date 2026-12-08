"""S4's own test (unrefereed): is the fibre Z(kappa) = V(R0,R1,R2,R3,DR1,DR2) a curve at the points where parity forces
its Jacobian down?  Probe of M163's (T0) ("E_0 is empty") on the stellarator-symmetric family.

For symmetric constants (omG = lFG = mFFG = mGGG = 0) the involution theta of M163 Theorem G.2 fixes
Fix = {d = -c, a = -dl t/2, v = -u, e = 0}. At a point q of Z(kappa) on Fix the 6x7 Jacobian J of the six generators
has rank <= 5 (parity). If rank J = 5, the tangent cone of Z(kappa) at q lies in {v in ker J : q_l(v) = 0}, where
q_l is the Hessian of l.N (N the numerators of the six generators, l spanning the left kernel of J). If q_l is not
identically zero on the 2-dim ker J, the tangent cone is at most two lines, so dim_q Z(kappa) = 1: no component of
dimension >= 2 passes through q.

Two kinds of points, exact over Q (python-flint, M163's toolkit fl.py read-only):
  (K) symmetric Killing points (D(q) = 0): t, c, dl, omF, lGG, mFGG random; the rest solved;
  (F) non-stationary theta-fixed points: t, c, u and dl, hF, hFF, omF, lFF, lGG random; hFFF from R0, (mFFF, mFGG)
      from R1 = DR1 = 0, hFFFF from R3; then all eight rows are checked to vanish.
Usage: swarm/sw run S4 rounds/R19/strategy/symfibre.py [n_points] [seed]
"""
import sys, os, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "swarm", "M163", "lane", "work"))
from fl import *            # noqa: F401,F403  (M163's exact toolkit; loads M163's staged rows/)
from flint import fmpq_mat, fmpq
from fractions import Fraction

T0 = time.time()
def Q(x):
    x = Fraction(x); return fmpq(x.numerator, x.denominator)
def F(r): return Fraction(int(r.p), int(r.q))

S = Sys(consts=None, free=CONST)
names = S.names
NUM = {"R0": S.rows["R0_Xi"], "R1": S.rows["R1_W12"], "R2": S.rows["R2_W21"], "R3": S.rows["R3_H04"]}
NUM["DR1"] = S.D(NUM["R1"]); NUM["DR2"] = S.D(NUM["R2"])
ORDER = ("R0", "R1", "R2", "R3", "DR1", "DR2")
print("built the six generators in %.1f s; terms:" % (time.time() - T0), {k: len(NUM[k][0]) for k in ORDER})
CI = [names.index(x) for x in CHART]
# first and second derivatives of the numerators w.r.t. the chart variables (symbolic, once)
D1 = {k: [NUM[k][0].derivative(i) for i in CI] for k in ORDER}
D2 = {k: [[D1[k][a].derivative(CI[b]) for b in range(7)] for a in range(7)] for k in ORDER}
print("derivatives in %.1f s" % (time.time() - T0))

def ev_num(p, v): return F(p(*[Q(v[n]) for n in names]))
def ev(x, v):
    num, sh = x
    return ev_num(num, v) / (v["t"] ** sh[0] * v["c"] ** sh[1] * v["d"] ** sh[2])
def solve_affine(x, name, v, target=Fraction(0)):
    v0 = dict(v); v0[name] = Fraction(0); v1 = dict(v); v1[name] = Fraction(1)
    f0, f1 = ev(x, v0), ev(x, v1)
    return (target - f0) / (f1 - f0)
def mat(rows): return fmpq_mat(len(rows), len(rows[0]), [Q(x) for r in rows for x in r])

def kernel(M):
    """exact right kernel basis of an fmpq_mat (list of column vectors as lists of Fractions)"""
    R, rank = M.rref()
    n = M.ncols(); piv = []
    r = 0
    for j in range(n):
        if r < rank and R[r, j] != 0:
            piv.append(j); r += 1
    free = [j for j in range(n) if j not in piv]
    basis = []
    for f in free:
        vec = [Fraction(0)] * n; vec[f] = Fraction(1)
        for i, pj in enumerate(piv):
            vec[pj] = -F(R[i, f])
        basis.append(vec)
    return basis

def analyse(v, label):
    assert all(ev(NUM[k], v) == 0 for k in ORDER), "generators do not vanish"
    assert all(ev(S.rows[n], v) == 0 for n in ROWS), "rows do not vanish"
    Dq = [ev(S.field[x], v) for x in CHART]
    stat = all(x == 0 for x in Dq)
    J = [[ev_num(D1[k][i], v) for i in range(7)] for k in ORDER]        # numerators: same kernel as the generators
    Jm = mat(J); rk = Jm.rank()
    K = kernel(Jm)                                    # right kernel (7 - rk vectors)
    L = kernel(Jm.transpose())                        # left kernel (6 - rk vectors)
    H = {k: [[ev_num(D2[k][a][b], v) for b in range(7)] for a in range(7)] for k in ORDER}
    forms = []
    for l in L:
        Hl = [[sum(l[i] * H[k][a][b] for i, k in enumerate(ORDER)) for b in range(7)] for a in range(7)]
        qf = [[sum(K[i][a] * Hl[a][b] * K[j][b] for a in range(7) for b in range(7)) for j in range(len(K))] for i in range(len(K))]
        forms.append(qf)
    out = "%s: stationary=%s, rank J = %d, dim ker = %d, left kernel = %d" % (label, stat, rk, len(K), len(L))
    if len(K) == 2 and forms:
        q = forms[0]
        nz = any(x != 0 for r in q for x in r)
        det = q[0][0] * q[1][1] - q[0][1] * q[1][0]
        out += "; q on ker J: %s, det %s" % ("nonzero" if nz else "ZERO", "!= 0 (two lines)" if det != 0 else "= 0 (one double line)")
        out += " -> dim_q Z = 1" if nz else " -> inconclusive at second order"
    elif len(K) == 1:
        out += " -> smooth curve point"
    else:
        out += "; %d quadratic forms on a %d-dim kernel (not analysed further)" % (len(forms), len(K))
        out += "; forms nonzero: %s" % [any(x != 0 for r in qf for x in r) for qf in forms]
    print(out, flush=True)
    return rk

def sym_lower(rnd):
    rr = lambda: Fraction(rnd.randint(-9, 9) or 1, rnd.randint(1, 5))
    v = {n: Fraction(0) for n in names}
    return v, rr

def killing_point(rnd):
    v, rr = sym_lower(rnd)
    for n in ("t", "c", "dl", "omF", "lGG", "mFGG"): v[n] = rr()
    t, c, dl = v["t"], v["c"], v["dl"]
    v["d"] = -c
    v["a"] = c + v["d"] - dl * t / 2
    sig = dl * t + 2 * (c - v["d"])
    v["u"], v["v"], v["e"] = -sig, sig, Fraction(0)
    v["hF"] = v["a"] ** 2 + 2 * dl * t * c
    v["hFF"] = solve_affine(S.A, "hFF", v, sig ** 2)
    v["lFF"] = solve_affine(S.field["e"], "lFF", v)
    assert all(ev(S.field[x], v) == 0 for x in CHART)
    v["hFFF"] = solve_affine(NUM["R0"], "hFFF", v)
    # R1 = 0 and R2 = 0 for mFFF (mFFG = mGGG = 0, mFGG chosen); then R3 for hFFFF
    v["mFFF"] = solve_affine(NUM["R1"], "mFFF", v)
    v["hFFFF"] = solve_affine(NUM["R3"], "hFFFF", v)
    return v

def fixed_point(rnd):
    v, rr = sym_lower(rnd)
    for n in ("t", "c", "u", "dl", "hF", "hFF", "omF", "lFF", "lGG"): v[n] = rr()
    v["d"] = -v["c"]; v["a"] = -v["dl"] * v["t"] / 2; v["v"] = -v["u"]; v["e"] = Fraction(0)
    v["hFFF"] = solve_affine(NUM["R0"], "hFFF", v)
    # R1 and DR1 are affine in (mFFF, mFGG): solve the 2x2 system
    def coeffs(x):
        b = dict(v); b["mFFF"] = Fraction(0); b["mFGG"] = Fraction(0); f0 = ev(x, b)
        b1 = dict(b); b1["mFFF"] = Fraction(1); b2 = dict(b); b2["mFGG"] = Fraction(1)
        return ev(x, b1) - f0, ev(x, b2) - f0, f0
    a11, a12, r1 = coeffs(NUM["R1"]); a21, a22, r2 = coeffs(NUM["DR1"])
    det = a11 * a22 - a12 * a21
    if det == 0: return None
    v["mFFF"] = (-r1 * a22 + a12 * r2) / det
    v["mFGG"] = (-a11 * r2 + a21 * r1) / det
    v["hFFFF"] = solve_affine(NUM["R3"], "hFFFF", v)
    return v

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    rnd = random.Random(seed)
    for i in range(n):
        analyse(killing_point(rnd), "(K) symmetric Killing point %d" % i)
    for i in range(n):
        v = fixed_point(rnd)
        if v is None: print("(F) degenerate 2x2 system, skipped"); continue
        analyse(v, "(F) theta-fixed point %d" % i)
    print("done in %.1f s" % (time.time() - T0))
