"""M277. The three P4 rows on Killing data (k, sigma, tau constant), exact over Q.

Run: swarm/sw run M277 swarm/M277/killing_rows.py > swarm/M277/killing_rows.txt
Substitute P0 = x, T0 = T, all higher jets 0 in X162's rows (particular branch, c03 and j2 free), and
T from the Riccati equation: 2 n T / K = -(x^2 + n^2 (1 - K^-2)).  Prints each row as a polynomial in the
constants with coefficients in Q(k, n, x), and the solved forms.
"""
import sys
sys.path.insert(0, "swarm/X162")
import cartesian as C
import sympy as sp

rows = C.raw(top=4, plateau=False)
k, n, x, T = sp.symbols("k n x T")
names = C.names
sub = {"k": k, "ki": 1 / k, "nu": n, "ni": 1 / n, "x": x, "P0": x, "T0": T}
consts = "b20 b11 b02 c30 c21 c12 c03 I2 I4 pp j2".split()
sym = {s: sp.Symbol(s) for s in consts}


def to_sympy(f):
    out = 0
    for mon, c in f.to_dict().items():
        term = sp.Rational(int(c.p), int(c.q))
        for name, e in zip(names, mon):
            e = int(e)
            if not e:
                continue
            if name in sub:
                term *= sub[name] ** e
            elif name in sym:
                term *= sym[name] ** e
            else:
                term = 0   # higher jets and pairs vanish on Killing data
                break
        out += term
    return out


K = k**2
Tric = -K * (x**2 + n**2 * (1 - 1 / K**2)) / (2 * n)
sig = sp.Symbol("sigma")
print("Killing data: K = k^2, x = -n sigma, p = x, T = tau - I2 + n/K constant")
print("Riccati: T =", sp.factor(Tric), " i.e. I2 = tau + (n/2)(K (1 + sigma^2) + 1/K)")
res = {}
for s in ("Q2", "C32", "Q3"):
    f = sp.expand(to_sympy(rows[s]).subs(T, Tric))
    res[s] = f
    print(f"\n{s} on Killing data, as a polynomial in the constants (I2 kept as a symbol):")
    poly = sp.Poly(f, *[sym[c] for c in consts])
    for mon, c in poly.terms():
        name = "*".join(f"{cn}^{e}" if e > 1 else cn for cn, e in zip(consts, mon) if e) or "1"
        print(f"  [{name}] {sp.factor(c)}")
# solved forms
b20 = sp.solve(res["Q2"], sym["b20"])
print("\nQ2 = 0 solved for b20:", sp.factor(b20[0]))
I4 = sp.solve(res["C32"], sym["I4"])
print("\nC32 = 0 solved for I4 (coefficient of I4 is -1):", sp.factor(I4[0]))
cj = sp.Poly(res["Q3"], sym["j2"]).all_coeffs()
print("\nQ3 is affine in j2 with coefficient", sp.factor(cj[0]) if len(cj) == 2 else cj)
for c in ("c03", "c21", "c30", "c12", "I4"):
    print(f"  Q3 coefficient of {c}:", sp.factor(sp.diff(res['Q3'], sym[c])))
print("\ndone")
