"""M294 Task 1. The n = 0 rows of shape degree 2 and 3 ARE X156's energy equation and two moments (exact).

Input: scratch/M294_ref/free0_rows.json (free0.py; free axis, n = 0, constant beta_1..3 and b through 4).
Notation: x = (log k)' = P0, y = tau - I2 = T0 - I2, w = k^2, m = -sigma (then m' = 2y/w by the degree-1 pairing),
E = x^2 + y^2 + w/4, r = x^2 + y^2.  X156 / fact 68049543:
    S = x y' - y x' + (E + r) y,  G = g + w^2/16 - (x' - 2y^2)^2 - (y' + 2xy)^2 - lam S,  T = G/w - C y - m S',
    M1 := S'' - w{p1 + 2 p2 m + p3 (m^2 + w^-2)} + alpha,   M2 := T' - w{p0 + 2 p1 m + p2 (m^2 + w^-2)} + beta.
Claims (all exact):
  (a) c21 = (4/3) E' - B10/3                                                    [identity in the free jet]
  (b) c20 = (2/3) k (F2' - x F2) + ..., c30 = (3/4) k (F3' - x F3) + ...       [pivots 2k/3, 3k/4: solve f_2', f_3']
  (c) after (b), c31 and c32 contain no f_2, f_3 and, wherever E' = 0,
        c32 = -M1,   c31 = -2 M2,
      with lam = 2 I2, C = 2 I2 + B01/2, g = 2E^2 - lam^2 E/2, (p0, p1, p2, p3) = (0, j2/4, 0, 3 j2/4),
      alpha = (B01 b02 + 2 B2d + 4 I4)/4,  beta = (3 B01 b11 - 8 B10 + 12 B2c)/24.
      Proof of 'wherever E' = 0': on {r != 0} X156's chart x' = (2y-h)y - w/4, y' = (h-2y)x is exact
      (E' = 0 iff (x' + w/4, y') is orthogonal to (x, y)); there the identity is a polynomial identity in
      (x, y, k, sigma, h, h', h'').  On the interior of {r = 0} all derivatives of x, y vanish: checked directly.
      Both sides are continuous, so the identity holds on the closure, i.e. everywhere.
"""
import json
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq_mpoly, fmpq

d = json.load(open("scratch/M294_ref/free0_rows.json"))
names = d.pop("names")
ring = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ring.gens()))
zero = ring.constant(0)
k, ki = g["k"], g["ki"]
rows = {key: fmpq_mpoly(val, ring) for key, val in d.items()}
funs = sorted({s.rstrip("p") for s in names if s.startswith("F")})
rates = {"k": k*g["P0"], "ki": -ki*g["P0"], "sg": 2*(g["I2"] - g["T0"])*ki**2}
for s in names:
    if (s[0] in "PT" and s[1:].isdigit()):
        nxt = f"{s[0]}{int(s[1:]) + 1}"
        if nxt in g:
            rates[s] = g[nxt]
    if s.startswith("F") and s + "p" in g:
        rates[s] = g[s + "p"]


def red(f):
    return f % (k*ki - 1)


def D(f):
    deg = dict(zip(names, f.degrees()))
    return red(sum((f.derivative(s)*r for s, r in rates.items() if deg[s] > 0), zero))


# (a)
x, y = g["P0"], g["T0"] - g["I2"]
E = x*x + y*y + k*k/4
assert red(rows["c21"] - (4*D(E) - g["B10"])/3) == 0
print("(a) c21 = (4/3) E' - B10/3                       CHECKED")


# (b)
def solve_free(row, F, c):
    assert row.derivative(F + "p") == c*k, "pivot"
    assert red(row - c*k*(g[F + "p"] - x*g[F])).derivative(F + "p") == 0
    return red(-(row - c*k*g[F + "p"])*ki/c)          # = F'


def subst(f, F, imgs):
    vals = [imgs[len(s) - len(F) - 1] if (s.startswith(F + "p") and set(s[len(F):]) == {"p"}
                                          and len(s) - len(F) <= len(imgs)) else g[s] for s in names]
    return red(f.compose(*vals))


def chain(F, expr, depth, prev=lambda f: f):
    imgs = [expr]
    for _ in range(depth - 1):
        imgs.append(subst(prev(D(imgs[-1])), F, imgs))
    return imgs


e2 = solve_free(rows["c20"], "F2", fmpq(2, 3))
im2 = chain("F2", e2, 6)
s2 = {key: subst(val, "F2", im2) for key, val in rows.items()}
e3 = solve_free(s2["c30"], "F3", fmpq(3, 4))
im3 = chain("F3", e3, 4, prev=lambda f: subst(f, "F2", im2))
s3 = {key: subst(val, "F3", im3) for key, val in s2.items()}
for key in ("c31", "c32"):
    deg = dict(zip(names, s3[key].degrees()))
    assert all(deg[s] <= 0 for s in names if s.startswith("F"))
    raw = dict(zip(names, rows[key].degrees()))
    assert all(raw[s] <= 0 for s in names if s.startswith("F3") or s.startswith("F4"))
    assert s3[key] == s2[key]
print("(b) f_2', f_3' solved with pivots 2k/3, 3k/4; reduced c31, c32 contain no f_2, f_3   CHECKED")
print("    (the raw c31, c32 contain no f_3 at all: only c20 is needed to eliminate f; c30 is not used)")

# (c) in sympy, X156 chart
LEV = 8
X, Y, K, SG = sp.symbols("x y k sg")
hs = sp.symbols(f"h0:{LEV}")
cs = {s: sp.Symbol(s) for s in names if not (s in ("u", "v", "k", "ki", "sg") or s[0] in "PTF" and s != "pp2")}
I2, I4, j2, B10, B01, B2c, B2d = (cs[s] for s in "I2 I4 j2 B10 B01 B2c B2d".split())
b11, b02 = cs["b11"], cs["b02"]
w = K**2
chart = {X: (2*Y - hs[0])*Y - w/4, Y: (hs[0] - 2*Y)*X, K: K*X, SG: -2*Y/K**2}
for i in range(LEV - 1):
    chart[hs[i]] = hs[i + 1]


def Ds(f):
    assert not f.has(hs[-1])
    return sp.expand(sum(sp.diff(f, s)*r for s, r in chart.items()))


Ps, Ts = [X], [Y + I2]
for i in range(6):
    Ps.append(Ds(Ps[-1]))
    Ts.append(Ds(Ts[-1]))
loc = dict(cs)
loc.update({"k": K, "ki": 1/K, "sg": SG, **{f"P{i}": Ps[i] for i in range(7)}, **{f"T{i}": Ts[i] for i in range(7)}})


def to_sym(f, sub=loc):
    return sp.expand(sp.sympify(str(f).replace("^", "**"), locals=sub))


r = X*X + Y*Y
Es = r + w/4
assert Ds(Es) == 0
m = -SG
lam, Cc = 2*I2, 2*I2 + B01/2
gg = 2*Es**2 - lam**2*Es/2
p0, p1, p2, p3 = 0, j2/4, 0, 3*j2/4
alpha = (B01*b02 + 2*B2d + 4*I4)/4
beta = (3*B01*b11 - 8*B10 + 12*B2c)/24
Sx = sp.expand(X*Ds(Y) - Y*Ds(X) + (Es + r)*Y)
Gx = gg + w**2/16 - (Ds(X) - 2*Y**2)**2 - (Ds(Y) + 2*X*Y)**2 - lam*Sx
Tx = sp.expand(Gx/w - Cc*Y - m*Ds(Sx))
M1 = sp.expand(Ds(Ds(Sx)) - w*(p1 + 2*p2*m + p3*(m**2 + 1/w**2)) + alpha)
M2 = sp.expand(Ds(Tx) - w*(p0 + 2*p1*m + p2*(m**2 + 1/w**2)) + beta)
c31, c32 = to_sym(s3["c31"]), to_sym(s3["c32"])
assert sp.expand(c32 + M1) == 0
assert sp.expand(c31 + 2*M2) == 0
print("(c) on {r != 0}: c32 = -M1, c31 = -2 M2 (X156 chart, polynomial identity)   CHECKED")
# interior of {r = 0}: x = y = 0 with all derivatives; then k' = 0, sigma' = 0
flat = dict(cs)
flat.update({"k": K, "ki": 1/K, "sg": SG, **{f"P{i}": 0 for i in range(11)},
             **{f"T{i}": (I2 if i == 0 else 0) for i in range(11)}})
c31f, c32f = to_sym(s3["c31"], flat), to_sym(s3["c32"], flat)
# M1, M2 at x = y = 0: S = 0, T = (g + w^2/16)/w with w constant, so S'' = T' = 0
M1f = sp.expand(-w*(p1 + 2*p2*m + p3*(m**2 + 1/w**2)) + alpha)
M2f = sp.expand(-w*(p0 + 2*p1*m + p2*(m**2 + 1/w**2)) + beta)
assert sp.expand(c32f + M1f) == 0 and sp.expand(c31f + 2*M2f) == 0
print("(c) on int{r = 0}: the same identities                                    CHECKED")
print("PASS theorem1: rows c20, c21, c31, c32 = energy equation and X156's two moments (68049543)")
