"""Independent check of the resonant Killing data of Theorem G (plain Python, only rows/laurent.py, exact fractions).

Takes the 40-digit values of (c, omF, lGG, mFGG, mu, x, y) printed by resonant_exact.py, rounds them to rationals, and
at these rational values:
  * solves hF, hFF, lFF, hFFF, mFFF, hFFFF exactly; checks D(p) = 0 and R0(p) = ... = R7(p) = 0 exactly;
  * computes Lam = dD/dP(p) and dR_i(p), i = 0..7, by differentiating the Laurent polynomials of the files;
  * prints the residuals of Lam^2 e+ = mu e+ and of dR_i.e+ = 0, dR_i.(Lam e+) = 0 for all eight rows
    (they are of the size of the rounding error, 1e-38, if the datum is what Theorem G says).
Usage: python3 work/resonant_check_laurent.py [axi|hel]
"""
import sys, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rows"))
import laurent
from laurent import ALL, CHART, ROWS, ev

mode = sys.argv[1] if len(sys.argv) > 1 else "axi"
if mode == "axi":
    T0 = Fr(-1)
    c, omF, lGG, mFGG, mu, x, y = [Fr(s) for s in (
        "-0.1818216669284175270066053412192013380747", "4.290364395126291658039376574976351034069",
        "3.885960254000252385989000844517989377601", "-19.38769371877492795753077858390657044545",
        "0.2627605025061430203922294827760399499023", "-0.05665343001865039629402156849312006537242",
        "1.088575433438151659575208788657684436675")]
    dl = -4 * c / T0
else:
    T0 = Fr(-1); dl = Fr(1)
    c, omF, lGG, mFGG, mu, x, y = [Fr(s) for s in (
        "0.1902782389342429319896739984356443717778", "4.285955404749348464258988366494636525683",
        "2.920932346869135162975939695865040929577", "-13.37247616328495148520871750286048758516",
        "0.5883637738668055808004923666093174161826", "-0.01729416501131258527935473834717606610827",
        "-1.480877555289519836760287884513308800754")]

L = laurent.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rows"))
sig = dl * T0 + 4 * c
a = -dl * T0 / 2
pt = {k: Fr(0) for k in ALL}
pt.update({"t": T0, "c": c, "d": -c, "a": a, "u": -sig, "v": sig, "e": Fr(0), "dl": dl, "omF": omF, "lGG": lGG, "mFGG": mFGG})
pt["hF"] = a * a + 2 * dl * T0 * c

def solve(f, name, target=Fr(0)):
    p0 = dict(pt); p0[name] = Fr(0); p1 = dict(pt); p1[name] = Fr(1)
    f0, f1 = ev(f, p0), ev(f, p1)
    pt[name] = (target - f0) / (f1 - f0)

solve(L.A, "hFF", sig * sig)
solve(L.field["e"], "lFF")
solve(L.chart["R0_Xi"], "hFFF")
solve(L.chart["R1_W12"], "mFFF")
solve(L.chart["R3_H04"], "hFFFF")
print("mode %s: D(p) = 0 exactly: %s ; R0..R7(p) = 0 exactly: %s" % (
    mode, all(ev(L.field[k], pt) == 0 for k in CHART), [ev(L.chart[n], pt) == 0 for n in ROWS]))

def grad(f):
    out = []
    for i in range(7):
        df = {}
        for ex, co in f.items():
            if ex[i]:
                k = list(ex); k[i] -= 1
                df[tuple(k)] = df.get(tuple(k), 0) + co * ex[i]
        out.append(ev(df, pt))
    return out

Lam = [grad(L.field[k]) for k in CHART]
dR = [grad(L.chart[n]) for n in ROWS]
ep = [Fr(1), x, -x, -dl / 2, y, -y, Fr(0)]
w = [sum(Lam[i][j] * ep[j] for j in range(7)) for i in range(7)]
Lw = [sum(Lam[i][j] * w[j] for j in range(7)) for i in range(7)]
print("   max |Lam^2 e+ - mu e+| = %.2e   (|e+| ~ 1, mu = %.6f)" % (max(abs(float(Lw[i] - mu * ep[i])) for i in range(7)), float(mu)))
for i, n in enumerate(ROWS):
    r = dR[i]
    nr = max(abs(float(q)) for q in r)
    print("   %-7s dR.e+ / |dR| = %9.2e    dR.(Lam e+) / |dR| = %9.2e" % (
        n, float(sum(r[j] * ep[j] for j in range(7))) / nr, float(sum(r[j] * w[j] for j in range(7))) / nr))

# ---- second-order coefficients rho (Theorem G.5), independent recomputation in 50-digit floating point
from mpmath import mp
mp.dps = 50
def d1(f, i):
    df = {}
    for ex, co in f.items():
        if ex[i]:
            k = list(ex); k[i] -= 1
            df[tuple(k)] = df.get(tuple(k), 0) + co * ex[i]
    return df
def hess(f):
    return mp.matrix([[mp.mpf(q.numerator) / q.denominator for q in (ev(d1(d1(f, i), j), pt) for j in range(7))] for i in range(7)])
def M(q): return mp.mpf(q.numerator) / q.denominator
Lm = mp.matrix([[M(q) for q in row] for row in Lam])
HD = [hess(L.field[k]) for k in CHART]
lam = mp.sqrt(M(mu))
epm = mp.matrix([M(q) for q in ep]); wm = mp.matrix([M(q) for q in w])
for sgn, nm in ((1, "e1"), (-1, "e2")):
    e = epm + sgn * wm / lam
    B = mp.matrix([(e.T * HD[k] * e)[0, 0] for k in range(7)])
    q = mp.lu_solve(Lm - 2 * sgn * lam * mp.eye(7), -B / 2)
    out = []
    for i, n in enumerate(ROWS[:4]):
        r = mp.matrix([[M(x_) for x_ in dR[i]]])
        out.append(mp.nstr((r * q)[0, 0] + (e.T * hess(L.chart[n]) * e)[0, 0] / 2, 15))
    print("   rho_%s(R0..R3) = %s   (|Lam e - (+-lam) e| = %s)" % (nm, out, mp.nstr(mp.norm(Lm * e - sgn * lam * e), 3)))

# ---- the same numbers without any derivative of the rows: R_i(p + eps e1 + eps^2 q1) / eps^2 -> rho_1(R_i), and
#      D(p + eps e1 + eps^2 q1) - (lam eps e1 + 2 lam eps^2 q1) = O(eps^3)   (exact evaluation at rational points)
def Q(xm): return Fr(mp.nstr(xm, 45))
e = epm + wm / lam
B = mp.matrix([(e.T * HD[k] * e)[0, 0] for k in range(7)])
q = mp.lu_solve(Lm - 2 * lam * mp.eye(7), -B / 2)
for eps in (Fr(1, 10 ** 4), Fr(1, 10 ** 6)):
    p2 = dict(pt)
    for i, k in enumerate(CHART):
        p2[k] = pt[k] + eps * Q(e[i]) + eps * eps * Q(q[i])
    rr = [float(ev(L.chart[n], p2) / eps ** 2) for n in ROWS[:4]]
    dd = max(abs(float((ev(L.field[k], p2) - Q(lam) * eps * Q(e[i]) - 2 * Q(lam) * eps * eps * Q(q[i])) / eps ** 3)) for i, k in enumerate(CHART))
    print("   eps = %.0e: R_i(p + eps e1 + eps^2 q1)/eps^2 = %s ; |D - (lam eps e1 + 2 lam eps^2 q1)|/eps^3 = %.3g" % (float(eps), ["%.8f" % x_ for x_ in rr], dd))
