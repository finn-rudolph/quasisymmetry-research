"""M189: third exact check of Lemma F (proof.md), the whole induction step as one linear system.

No hand reduction is used.  For m = 2..5 and one Fourier mode e^{i k phi} the unknowns are all
coefficients of
    u_m, b_m, Z_m, u_{m+1}, b_{m+1}, Z_{m+1}   (homogeneous parts of W = K - R),   h_{m-1}, h_m.
The equations are every monomial coefficient of
    the three rows of (L_W g)(B, .) = -h eta   in degrees m-1 and m,
    div W = 0                                  in degrees m-1 and m,
    B h = 0                                    in degree  m-1,
with background  s = s1 + s2, q = q1 + q2, Bphi = 1 + B1 + B2, eta_rho = q1 + e2, eta_y = s1 + g2
(s1 = a x + beta y, q1 = c x + a y; the second-order terms have fixed random rational coefficients)
and eta_phi dropped (it is O_{m+1} and multiplies h = O_{m-1}).
Claim checked: in every solution all coefficients of u_m, b_m, Z_m and h_{m-1} vanish.
Parameters: exact rationals, several random triples (a, beta, c) and the special loci beta = 0,
a = 0, a = beta = 0, a = beta = c = 0; k in {1, 2, 3, -1}.  Arithmetic over Q(i).

For m = 1 the lemma's step is not diagonal in Fourier modes (a depends on phi); there the script
checks Steps 1-3 only: every solution has u_1 = b_1 = 0 and Z_1 = f x.

Exit 0 on PASS, 1 on a failure.
Run: SW_MEM_GB=1 SW_THREADS=1 swarm/sw run M189 swarm/M189/checks/check_system.py
"""
import sys
import random
import sympy as sp
from sympy import QQ_I
from sympy.polys.matrices import DomainMatrix

x, y = sp.symbols("x y")
random.seed(189)


def rq():
    return sp.Rational(random.randint(-9, 9), random.randint(1, 7))


def hom(deg, tag, syms):
    cs = [sp.Symbol(f"{tag}_{deg}_{j}") for j in range(deg + 1)]
    syms.extend(cs)
    return sum(cs[j] * x**(deg - j) * y**j for j in range(deg + 1)), cs


def rnd(deg):
    return sum(rq() * x**(deg - j) * y**j for j in range(deg + 1))


def parts(expr):
    out = {}
    for (i, j), co in sp.Poly(sp.expand(expr), x, y).terms():
        out.setdefault(i + j, []).append(co)
    return out


def trunc(expr, d):
    e = sp.Poly(sp.expand(expr), x, y)
    return sum(co * x**i * y**j for (i, j), co in e.terms() if i + j <= d)


def system(m, a, beta, c, l, mode=True):
    """equations (list of linear expressions) and the unknowns; l = i k."""
    syms = []
    um, cu = hom(m, "u", syms)
    bm, cb = hom(m, "b", syms)
    Zm, cZ = hom(m, "Z", syms)
    um1, _ = hom(m + 1, "u", syms)
    bm1, _ = hom(m + 1, "b", syms)
    Zm1, _ = hom(m + 1, "Z", syms)
    if m >= 2:
        hm1, ch = hom(m - 1, "h", syms)
        hm, _ = hom(m, "h", syms)
    else:                       # m = 1: the defect vanishes on the axis, h = O_1
        hm1, ch = sp.Integer(0), []
        hm, _ = hom(1, "h", syms)
    u, b, Z, h = um + um1, bm + bm1, Zm + Zm1, hm1 + hm
    D = m + 1
    rho = 1 + x
    invrho = sum((-x)**j for j in range(D + 1))
    s1, q1 = a * x + beta * y, c * x + a * y
    s, q = s1 + rnd(2), q1 + rnd(2)
    B1 = rnd(1) + rnd(2)
    invB = trunc(1 - B1 + B1**2, 2)
    eta_rho, eta_y = q1 + rnd(2), s1 + rnd(2)
    dphi = (lambda e: l * e)
    S_rp = sp.diff(b, x) - b * invrho + dphi(u) * invrho
    S_py = sp.diff(b, y) + dphi(Z) * invrho
    S_ry = sp.diff(u, y) + sp.diff(Z, x)
    row_r = 2 * s * sp.diff(u, x) + S_rp - q * S_ry + h * eta_rho * invB
    row_y = s * S_ry + S_py - 2 * q * sp.diff(Z, y) + h * eta_y * invB
    row_p = s * S_rp + 2 * (dphi(b) + u) * invrho - q * S_py
    div = sp.diff(u, x) + u * invrho + dphi(b) * invrho + sp.diff(Z, y)
    transport = s * sp.diff(h, x) + dphi(h) * invrho - q * sp.diff(h, y)
    eqs = []
    for expr, degs in ((row_r, (m - 1, m)), (row_y, (m - 1, m)), (row_p, (m - 1, m)), (div, (m - 1, m)),
                       (transport, (m - 1,) if m >= 2 else ())):
        pr = parts(expr)
        for d in degs:
            eqs.extend(pr.get(d, []))
        for d in range(0, min(degs) if degs else 0):       # lower degrees must be empty
            assert all(sp.expand(e) == 0 for e in pr.get(d, [])), "unexpected low-degree term"
    return eqs, syms, (cu, cb, cZ, ch)


def forced_zero(eqs, syms, targets):
    """True iff every solution of the homogeneous linear system has all target unknowns equal to zero.

    Exact reduced row echelon form over Q(i): unknown t is forced to zero iff the unit row e_t is in the
    row space, i.e. t is a pivot column whose pivot row has no other nonzero entry."""
    A, _ = sp.linear_eq_to_matrix(eqs, syms)
    dM = DomainMatrix.from_Matrix(A).convert_to(QQ_I)
    R, pivots = dM.rref()
    R = R.to_Matrix()
    prow = {col: r for r, col in enumerate(pivots)}
    good = True
    for t_ in targets:
        j = syms.index(t_)
        if j not in prow:
            good = False
            break
        row = R.row(prow[j])
        if any(row[k] != 0 for k in range(len(syms)) if k != j):
            good = False
            break
    return good, len(syms) - len(pivots)


ok = True
# m = 1: Steps 1-3
for trial in range(3):
    a, beta, c = rq(), rq(), rq()
    eqs, syms, (cu, cb, cZ, ch) = system(1, a, beta, c, sp.I * (trial + 1))
    # only the degree-0 rows of (F1), degree 1 of (F2) and degree 0 of div are meant here; the full list is stronger
    good, dim = forced_zero(eqs, syms, cu + cb + [cZ[1]])
    print(("ok   " if good else "FAIL ") + f"m=1 trial {trial}: u_1 = b_1 = 0, Z_1 = f x in every solution (kernel dim {dim})", flush=True)
    ok &= good

special = [("beta=0", lambda: (rq(), sp.Integer(0), rq())),
           ("a=0", lambda: (sp.Integer(0), rq(), rq())),
           ("a=beta=0", lambda: (sp.Integer(0), sp.Integer(0), rq())),
           ("a=beta=c=0", lambda: (sp.Integer(0), sp.Integer(0), sp.Integer(0))),
           ("c=0", lambda: (rq(), rq(), sp.Integer(0)))]
for m in range(2, 6):
    cases = [("random", lambda: (rq(), rq(), rq()))] * 3 + special
    for name, draw in cases:
        a, beta, c = draw()
        if name == "random" and beta == 0:
            beta = sp.Integer(1)
        for k in (1, 2, 3, -1):
            eqs, syms, (cu, cb, cZ, ch) = system(m, a, beta, c, sp.I * k)
            good, dim = forced_zero(eqs, syms, cu + cb + cZ + ch)
            if not good:
                print(f"FAIL m={m} {name} (a,beta,c)=({a},{beta},{c}) k={k}", flush=True)
            ok &= good
    print(("ok   " if ok else "FAIL ") + f"m={m}: W_m = 0 and h_(m-1) = 0 in every solution; 8 parameter cases x 4 modes", flush=True)

print("PASS" if ok else "FAILED")
sys.exit(0 if ok else 1)
