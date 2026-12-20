"""M299. Q2 on the stratum in collected form, and the resonance polynomial at the pole (sympy, exact).

(1) (3/2) Q2 =  4 e^2 (w w'' + w'^2) + e^2 (S/K) w' (8 w^2 - 2 n w) - S w'
              - 2 e^2 n w^3 (1 + A/K) + w^2 [e^2 n^2 - 2A + 2/K - 4 e^2 n I2 / K]
              + n w [(B-2) A + (5-B)/K + 2 I2^2 (1 - A/K) - 3K]
              + 3 n^2 K (b20 - b02 - 1/2) + A n^2 (2 - B/2) - n^2 I2^2 + 2 n I2 - pp
              + 3 n b11 S (n + 2 A w / K),          B := 8 b20 - 4 b02 + 2 pp,  e^2 = A^2 - 1.
(2) Linearisation at the pole:  w = i/l + d l^(r-1),  xi = 8 e^2 l^-2 (1 + (2 i d / r) l^r)  (so xi'/xi = 2 i w to first
    order in d).  The coefficient of d l^(r-4) in (3/2) Q2 is  4 i e^2 (r-1)(r+1)(r-2)/r.
"""
import sys
sys.path.insert(0, "swarm/M299")
import rows as R
import sympy as sp

rows = R.load()
names = R.NAMES
sy = {s: sp.Symbol(s) for s in names}
S, K, A, n, I2 = sy["S"], sy["K"], sy["A"], sy["n"], sy["I2"]
w, w1, w2 = sy["w0"], sy["w1"], sy["w2"]
b20, b11, b02, pp = sy["b20"], sy["b11"], sy["b02"], sy["pp"]
sy["Ki"] = 1 / K
sy["ni"] = 1 / n


def tosym(f):
    e = 0
    for mon, cf in f.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm, ex in zip(names, mon):
            if int(ex):
                t *= sy[nm] ** int(ex)
        e += t
    return e


Q2 = tosym(rows["Q2"])
e2 = A**2 - 1
B = 8 * b20 - 4 * b02 + 2 * pp
form = (4 * e2 * (w * w2 + w1**2) + e2 * (S / K) * w1 * (8 * w**2 - 2 * n * w) - S * w1
        - 2 * e2 * n * w**3 * (1 + A / K) + w**2 * (e2 * n**2 - 2 * A + 2 / K - 4 * e2 * n * I2 / K)
        + n * w * ((B - 2) * A + (5 - B) / K + 2 * I2**2 * (1 - A / K) - 3 * K)
        + 3 * n**2 * K * (b20 - b02 - sp.Rational(1, 2)) + A * n**2 * (2 - B / 2) - n**2 * I2**2 + 2 * n * I2 - pp
        + 3 * n * b11 * S * (n + 2 * A * w / K))
d1 = sp.simplify(sp.expand(sp.Rational(3, 2) * Q2 - form))
print("(1) (3/2) Q2 - collected form =", d1)

# (2) resonances: dominant part  4 e^2 (w w'' + w'^2) + 8 e^2 (S/K) w^2 w' - S w'  with S/K -> -i, S -> xi/(2i)
l, r, d = sp.symbols("l r d")
I = sp.I
wv = I / l + d * l**(r - 1)
xi = 8 * e2 / l**2 * (1 + 2 * I * d / r * l**r)
dom = 4 * e2 * (wv * sp.diff(wv, l, 2) + sp.diff(wv, l)**2) + 8 * e2 * (-I) * wv**2 * sp.diff(wv, l) - xi / (2 * I) * sp.diff(wv, l)
lin = sp.simplify(sp.diff(dom, d).subs(d, 0) * l**(4 - r))
print("(2) coefficient of d l^(r-4):", sp.factor(lin), "  expected 4 i e^2 (r-1)(r+1)(r-2)/r")
d2 = sp.simplify(lin - 4 * I * e2 * (r - 1) * (r + 1) * (r - 2) / r)
print("    difference:", d2, "| value at d = 0 (leading balance):", sp.simplify(dom.subs(d, 0)))
ok = d1 == 0 and d2 == 0 and sp.simplify(dom.subs(d, 0)) == 0
print("q2form:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
