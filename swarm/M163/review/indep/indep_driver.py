"""Referee's independent check of M163 Theorem G (resonant symmetric Killing data).

Engine: Singular (exact over Q) through qslib.singular.run, on the JET form of the rows (rows_jet.txt) with jets
built by indep.sing from field.txt; analysis in mpmath.  Independent of the lane's fl.py/laurent.py (python-flint,
chart rows).

Part I : the lane's seven equations (E) (dumped by the lane's own code, lane_eq_{axi,hel}.json) agree exactly with the
         referee's residuals at random rational parameter points (both families).
Part II: at the lane's certified axisymmetric datum z0 (40 digits): field and rows vanish exactly at the solved
         constants; spectrum of Lambda; the 28 x 7 matrix [dR_i Lambda^k] has a 2-dimensional near-kernel spanned by
         the eigenvectors at +-sqrt(mu); e+, w = Lambda e+ annihilated by dR_0..dR_7; the obstruction B = D''[e1,e2]
         is not in Im Lambda (left null vector test); det(Lambda -+ 2 lam); the second-order numbers rho_j(R_i).
Usage: python indep_driver.py SINGDIR LANE_EQ_DIR
"""
import os, sys, json, random, re
from fractions import Fraction
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
from qslib import singular
import sympy
import mpmath
from mpmath import mp

SINGDIR, EQDIR = sys.argv[1], sys.argv[2]
SCRIPT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "indep.sing")).read()

def par_text(mode, T0, DL0, C0, OMF0, LGG0, MFGG0, MU0, X0, Y0, hess=0, outfile="out.txt"):
    f = lambda q: "%d/%d" % (q.numerator, q.denominator)
    return ("int MODE = %d; number T0 = %s; number DL0 = %s; number C0 = %s; number OMF0 = %s; number LGG0 = %s;\n"
            "number MFGG0 = %s; number MU0 = %s; number X0 = %s; number Y0 = %s; int HESS = %d; string OUTFILE = \"%s\";\n"
            % (mode, f(T0), f(DL0), f(C0), f(OMF0), f(LGG0), f(MFGG0), f(MU0), f(X0), f(Y0), hess, outfile))

def run_sing(par, timeout=900):
    open(os.path.join(SINGDIR, "par.sing"), "w").write(par)
    cwd = os.getcwd(); os.chdir(SINGDIR)
    try:
        r = singular.run(SCRIPT, timeout=timeout, max_rss_gb=3.5, cores="0-7")
    finally:
        os.chdir(cwd)
    if not r.ok:
        print("SINGULAR RUN NOT OK:", r.reason); print(r.output[-3000:]); print(r.errors[-2000:], r.error_lines[:5]); sys.exit(3)
    return r.output

def parse_out(out):
    lines = out.splitlines()
    res = None
    for i, l in enumerate(lines):
        if l.startswith("residuals of the seven equations"):
            res = [Fraction(s.strip()) for s in lines[i + 1].split("|")]
    fld = [l for l in lines if l.startswith("field at p:")][0].split()[3:]
    rws = [l for l in lines if l.startswith("rows at p:")][0].split()[3:]
    const = [l for l in lines if l.startswith("solved constants:")][0]
    return res, fld, rws, const

# ---------------- Part I
print("Part I: the lane's equations (E) against the referee's residuals at random rational points")
random.seed(163)
def rq(lo=-40, hi=40, den=25):
    while True:
        q = Fraction(random.randint(lo, hi), random.randint(1, den))
        if q != 0:
            return q
allok = True
for mode, tag, npts in ((1, "axi", 3), (0, "hel", 2)):
    lane = json.load(open(os.path.join(EQDIR, "lane_eq_%s.json" % tag)))
    syms = sympy.symbols("c ci omF lGG mFGG mu x y")
    S = dict(zip(["c", "ci", "omF", "lGG", "mFGG", "mu", "x", "y"], syms))
    EQ = [sympy.sympify(s.replace("^", "**"), locals=S) for s in lane["EQ"]]
    for k in range(npts):
        T0 = Fraction(-1); DL0 = Fraction(1)
        z = dict(c=rq(), omF=rq(), lGG=rq(), mFGG=rq(), mu=rq(), x=rq(), y=rq())
        out = run_sing(par_text(mode, T0, DL0, z["c"], z["omF"], z["lGG"], z["mFGG"], z["mu"], z["x"], z["y"]))
        res, fld, rws, const = parse_out(out)
        sub = {S[n]: sympy.Rational(v.numerator, v.denominator) for n, v in z.items()}
        sub[S["ci"]] = 1 / sub[S["c"]]
        lanev = [(lambda r: Fraction(int(r.p), int(r.q)))(sympy.Rational(e.subs(sub))) for e in EQ]
        same = [a == b for a, b in zip(res, lanev)]
        zero_ok = all(s == "0" for s in fld) and all(s == "0" for s in rws)
        allok = allok and all(same) and zero_ok
        print("  %s point %d: D(p) = 0 and R0..R7(p) = 0 exactly: %s; the seven values equal the lane's exactly: %s"
              % (tag, k, zero_ok, same))
        print("     e.g. referee %s, lane %s" % (str(res[6])[:60], str(lanev[6])[:60]))
print("PART I:", "ALL EQUAL" if allok else "MISMATCH")

# ---------------- Part II
print("\nPart II: the certified axisymmetric datum, evaluated by the referee")
mp.dps = 60
Z0 = dict(c="-0.1818216669284175270066053412192013380747", omF="4.290364395126291658039376574976351034069",
          lGG="3.885960254000252385989000844517989377601", mFGG="-19.38769371877492795753077858390657044545",
          mu="0.2627605025061430203922294827760399499023", x="-0.05665343001865039629402156849312006537242",
          y="1.088575433438151659575208788657684436675")
zq = {k: Fraction(v) for k, v in Z0.items()}
outfile = "hess_axi.txt"
out = run_sing(par_text(1, Fraction(-1), Fraction(1), zq["c"], zq["omF"], zq["lGG"], zq["mFGG"], zq["mu"], zq["x"], zq["y"],
                        hess=1, outfile=outfile), timeout=3000)
res, fld, rws, const = parse_out(out)
print("  D(p) = 0 exactly:", all(s == "0" for s in fld), "; R0..R7(p) = 0 exactly:", all(s == "0" for s in rws))
print("  residuals of (E) at the 40-digit point:", [mp.nstr(mp.mpf(r.numerator) / r.denominator, 3) for r in res])
toks = open(os.path.join(SINGDIR, outfile)).read().split()
sec, cur = {}, None
for tk in toks:
    if re.match(r"^(LAM|DR\d|HD\d|HR\d)$", tk):
        cur = tk; sec[cur] = []
    else:
        q = Fraction(tk); sec[cur].append(mp.mpf(q.numerator) / q.denominator)
L = mp.matrix(7, 7)
for i in range(7):
    for j in range(7):
        L[i, j] = sec["LAM"][7 * i + j]
dR = {k: mp.matrix([sec["DR%d" % k]]) for k in range(8)}
HD = [mp.matrix(7, 7) for _ in range(7)]
for m in range(7):
    for i in range(7):
        for j in range(7):
            HD[m][i, j] = sec["HD%d" % (m + 1)][7 * i + j]
HR = [mp.matrix(7, 7) for _ in range(4)]
for m in range(4):
    for i in range(7):
        for j in range(7):
            HR[m][i, j] = sec["HR%d" % m][7 * i + j]
E, ER = mp.eig(L)
print("  spectrum of Lambda:", sorted([mp.nstr(e, 10) for e in E]))
O = []
for k in range(4):
    r = dR[k]
    for p in range(7):
        O.append([r[0, j] for j in range(7)]); r = r * L
Om = mp.matrix(O)
for i in range(Om.rows):
    nr = mp.sqrt(sum(Om[i, j] ** 2 for j in range(7)))
    for j in range(7): Om[i, j] /= nr
U, s, V = mp.svd_r(Om)
print("  singular values of the row-normalised [dR_i Lambda^k] (i<=3, k<=6):", [mp.nstr(q, 3) for q in s])
dl = 4 * zq["c"]  # dl = -4c/t, t = -1
dlm = mp.mpf(dl.numerator) / dl.denominator
x, y, mu = [mp.mpf(Z0[k]) for k in ("x", "y", "mu")]
ep = mp.matrix([1, x, -x, -dlm / 2, y, -y, 0])
w = L * ep
lam = mp.sqrt(mu)
print("  |Lambda w - mu e+| =", mp.nstr(mp.norm(L * w - mu * ep), 3))
print("  |dR_k e+|, |dR_k w| for k = 0..7:", [(mp.nstr(abs((dR[k] * ep)[0, 0]), 2), mp.nstr(abs((dR[k] * w)[0, 0]), 2)) for k in range(8)])
e1 = ep + w / lam; e2 = ep - w / lam
def D2(v1, v2): return mp.matrix([(v1.T * HD[m] * v2)[0, 0] for m in range(7)])
B = D2(e1, e2)
# left null vector of Lambda
Ut, st, Vt = mp.svd_r(L.T)
ell = mp.matrix([Vt[6, j] for j in range(7)])
print("  smallest singular value of Lambda:", mp.nstr(st[6], 3), "; |ell Lambda| =", mp.nstr(mp.norm(ell.T * L), 3))
print("  obstruction ell.B / (|ell| |B|) =", mp.nstr((ell.T * B)[0, 0] / (mp.norm(ell) * mp.norm(B)), 10),
      " (nonzero <=> B not in Im Lambda <=> lane's Omega != 0)")
for sgn, e in ((1, e1), (-1, e2)):
    M = L - 2 * sgn * lam * mp.eye(7)
    q = -mp.lu_solve(M, D2(e, e)) / 2
    rho = [(dR[k] * q)[0, 0] + (e.T * HR[k] * e)[0, 0] / 2 for k in range(4)]
    print("  e%d: det(Lambda - (%+d) 2 lam) = %s ; rho(R0..R3) = %s" % (1 if sgn > 0 else 2, sgn, mp.nstr(mp.det(M), 12),
          [mp.nstr(r, 15) for r in rho]))
print("lane's values: Omega = -0.0471921745408982 (other normalisation); det = +-0.788243463765;")
print("   rho_1 = -1.2070683469444, -2.61669938263091, 2.67549389586886, -0.499017099170225;")
print("   rho_2 = -1.2070683469444, -2.67549389586886, 2.61669938263091, -0.725973547999593")
