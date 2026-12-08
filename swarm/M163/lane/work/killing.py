"""Local rigidity at a Killing (stationary) point: exact rational linear algebra.

Usage: pyenv/bin/python work/killing.py [seed]

1. Pick a random rational stationary point p of D (t,c,d and delta,omF,omG,lFG,lGG random; a,u,v,eta,hF,hFF,lFF solved),
   then hFFF from R0 = 0 and the level-5 constants from R1..R7 = 0 (rank 3; two of them chosen at random).
2. Lambda = dD/dP at p (7x7); C = d(R0..R7)/dP at p (8x7).
3. Observability ranks: rank [C Lambda^k]_{k=0..6} and rank [dXi4 Lambda^k]_{k=0..6}.
4. Total version (constants free): tangent space at (p, kappa) of the scheme {D^k R_i = 0} in C^21.
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fl import *
from flint import fmpq_mat

def Q(x):
    x = Fraction(x); return fmpq(x.numerator, x.denominator)

def main(seed):
    rnd = random.Random(seed)
    S = Sys(consts=None, free=CONST)          # all 14 constants symbolic: 21 variables
    names = S.names
    def rr(): return Fraction(rnd.randint(-9, 9) or 1, rnd.randint(1, 5))
    val = {n: None for n in names}
    for n in ("t", "c", "d", "dl", "omF", "omG", "lFG", "lGG"):
        val[n] = rr()
    t, c, d, dl = val["t"], val["c"], val["d"], val["dl"]
    val["a"] = c + d - dl * t / 2
    sig = dl * t + 2 * (c - d)
    val["u"], val["v"], val["e"] = -sig, sig, Fraction(0)
    val["hF"] = val["a"] ** 2 + 2 * dl * t * c

    def ev(x, v):
        num, sh = x
        r = num(*[Q(v[n]) for n in names])
        return Fraction(int(r.p), int(r.q)) / (v["t"] ** sh[0] * v["c"] ** sh[1] * v["d"] ** sh[2])

    def solve_affine(x, name, target=Fraction(0)):
        """x affine in constant `name`: return value of name making x = target (other values in val; name unset -> 0/1 probing)."""
        v0 = dict(val); v0[name] = Fraction(0)
        v1 = dict(val); v1[name] = Fraction(1)
        for k in v0:
            if v0[k] is None: v0[k] = Fraction(0); v1[k] = Fraction(0)
        f0, f1 = ev(x, v0), ev(x, v1)
        return (target - f0) / (f1 - f0)

    # A = sigma^2 -> hFF ; E = 0 -> lFF  (A, D_e involve only lower constants)
    val["hFF"] = solve_affine(S.A, "hFF", sig ** 2)
    val["lFF"] = solve_affine(S.field["e"], "lFF")
    val["hFFF"] = solve_affine(S.rows["R0_Xi"], "hFFF")
    # level-5: rows affine in 5 constants
    L5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")
    base = dict(val)
    for k in L5: base[k] = Fraction(0)
    M = []
    for n in ROWS[1:]:
        f0 = ev(S.rows[n], base)
        row = []
        for k in L5:
            b1 = dict(base); b1[k] = Fraction(1)
            row.append(ev(S.rows[n], b1) - f0)
        M.append(row + [f0])
    Mq = fmpq_mat(7, 6, [Q(x) for r in M for x in r])
    rkL = fmpq_mat(7, 5, [Q(x) for r in M for x in r[:5]]).rank()
    print("level-5 rows at the stationary point: rank of 7x5 coefficient matrix =", rkL, ", augmented rank =", Mq.rank())
    # choose mFGG, mGGG at random, solve hFFFF, mFFF, mFFG from three independent rows
    val["mFGG"], val["mGGG"] = rr(), rr()
    import sympy
    Ms = sympy.Matrix([[sympy.Rational(x.numerator, x.denominator) for x in r] for r in M])
    h4, m1, m2 = sympy.symbols("h4 m1 m2")
    vec = sympy.Matrix([h4, m1, m2, sympy.Rational(val["mFGG"].numerator, val["mFGG"].denominator),
                        sympy.Rational(val["mGGG"].numerator, val["mGGG"].denominator), 1])
    sol = sympy.solve(list(Ms * vec), [h4, m1, m2], dict=True)
    assert len(sol) == 1, sol
    for k, s in zip(("hFFFF", "mFFF", "mFFG"), (h4, m1, m2)):
        q = sympy.Rational(sol[0][s]); val[k] = Fraction(int(q.p), int(q.q))
    # checks: D(p) = 0 and all rows vanish
    assert all(ev(S.field[x], val) == 0 for x in CHART), "not stationary"
    assert all(ev(S.rows[n], val) == 0 for n in ROWS), "rows do not vanish"
    print("stationary point in Z found: D(p)=0 and R0..R7(p)=0 exactly")
    print("  p =", {k: str(val[k]) for k in CHART})
    print("  constants =", {k: str(val[k]) for k in CONST})

    def grad(x):
        """exact gradient of the Laurent element x = num/mono w.r.t. all 21 variables at val"""
        num, sh = x
        f = ev(x, val)
        g = []
        for i, n in enumerate(names):
            dn = num.derivative(i)
            r = dn(*[Q(val[m]) for m in names])
            gi = Fraction(int(r.p), int(r.q)) / (val["t"] ** sh[0] * val["c"] ** sh[1] * val["d"] ** sh[2])
            if n in ("t", "c", "d"):
                gi -= sh[("t", "c", "d").index(n)] * f / val[n]
            g.append(gi)
        return g

    GD = [grad(S.field[x]) for x in CHART]          # 7 x 21
    GR = [grad(S.rows[n]) for n in ROWS]            # 8 x 21
    Lam = fmpq_mat(7, 7, [Q(GD[i][j]) for i in range(7) for j in range(7)])
    C = fmpq_mat(8, 7, [Q(GR[i][j]) for i in range(8) for j in range(7)])
    print("rank Lambda =", Lam.rank(), "  det Lambda != 0:", Lam.det() != 0)
    cp = Lam.charpoly()
    print("charpoly(Lambda) =", cp)
    print("  factorization over Q:", [(str(f), m) for f, m in cp.factor()[1]])

    def krylov(Cm, A, n):
        rows = []
        X = Cm
        for k in range(n):
            rows.append(X); X = X * A
        r, cdim = len(rows) * Cm.nrows(), Cm.ncols()
        ent = []
        for X in rows:
            for i in range(X.nrows()):
                for j in range(X.ncols()):
                    ent.append(X[i, j])
        return fmpq_mat(r, cdim, ent)

    print("observability rank, all rows R0..R7      : rank [C Lambda^k]_{k<7} =", krylov(C, Lam, 7).rank(), "(7 = no surviving mode)")
    C0 = fmpq_mat(1, 7, [C[0, j] for j in range(7)])
    print("observability rank, level 4 only (dXi_4) : rank [dXi4 Lambda^k]_{k<7} =", krylov(C0, Lam, 7).rank())
    for i, n in enumerate(ROWS):
        Ci = fmpq_mat(1, 7, [C[i, j] for j in range(7)])
        print("   single row %-7s: Krylov rank %d" % (n, krylov(Ci, Lam, 7).rank()))
    # total version: Lam~ = [[dD/dP, dD/dkappa],[0,0]] on C^21, Cfull = dR/d(P,kappa)
    LamT = fmpq_mat(21, 21, [Q(GD[i][j]) if i < 7 else Q(0) for i in range(21) for j in range(21)])
    CT = fmpq_mat(8, 21, [Q(GR[i][j]) for i in range(8) for j in range(21)])
    KT = krylov(CT, LamT, 21)
    print("total space (constants free): rank of [dR Lam~^k]_{k<21} =", KT.rank(), " => Zariski tangent space of the invariant scheme has dim", 21 - KT.rank(), "(Killing family: 10)")
    # tangent space of the Killing family: ker Lam~ intersect ker dR
    stack = fmpq_mat(15, 21, [Q(GD[i][j]) for i in range(7) for j in range(21)] + [Q(GR[i][j]) for i in range(8) for j in range(21)])
    print("tangent space of Stat∩Z (ker dD ∩ ker dR): dim", 21 - stack.rank())

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
