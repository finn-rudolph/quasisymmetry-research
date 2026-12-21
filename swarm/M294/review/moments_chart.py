"""M294 referee. Theorem A, step 3-5, re-derived on the referee's OWN rows (x87_n0.py, X87 geometry) with the
referee's own reduction.  Neither theorem1.py's h-chart nor cert1.py's pseudo-division is used.

(a) c21 - (4/3) E' is a constant (expected -B10/3), E = x^2 + y^2 + k^2/4, x = (log k)', y = tau - I2.
(b) c20 = (2k/3)(f2' - x f2) + (no f2):  f2' is solved; then all f2-derivatives in c31, c32 are replaced
    (top first); the result contains no f2 and no f3.
(c) Two charts of {E' = 0}:
      y-chart (y != 0):  y' = -x (x' + k^2/4)/y   (ring with 1/y), x-jets free;
      x-chart (x != 0):  x' = -y y'/x - k^2/4     (ring with 1/x), tau-jets free.
    In each chart the derivation is built so that D E = 0 identically.  X156's M1, M2 (68049543) are built from
    their definitions with the constants of M294 result.md §2 step 5, and c32 + M1 = 0, c31 + 2 M2 = 0 are
    checked as identities in the chart ring.  Union of the charts = {r != 0}.
(d) Interior of {r = 0}: x = y = 0 with all derivatives, k constant, sigma constant.
"""
import json
import sys
from flint import fmpq_mpoly_ctx, fmpq_mpoly, Ordering, fmpq

top = 3
d = json.load(open("scratch/M294_ref/x87_rows_3.json"))
names = d.pop("names")
R = fmpq_mpoly_ctx.get(names, Ordering.lex)
g = dict(zip(names, R.gens()))
k, L, s = g["k"], g["L"], g["s"]
LEV = 12
I2, I4, j2 = g["I2"], g["I4"], g["j2"]
rows = {key: fmpq_mpoly(val, R) for key, val in d.items()}


def red(f):
    return f % (k*L - 1)


der = {"k": k*g["x0"], "L": -L*g["x0"], "s": 2*(I2 - g["t0"])*L**2}
for a in "xt":
    for i in range(LEV - 1):
        der[f"{a}{i}"] = g[f"{a}{i+1}"]
for m in (2, 3, 4):
    for i in range(LEV - 1):
        der[f"F{m}_{i}"] = g[f"F{m}_{i+1}"]


def D(f):
    deg = dict(zip(names, f.degrees()))
    return red(sum((f.derivative(v)*e for v, e in der.items() if deg[v] > 0), R.constant(0)))


x, y = g["x0"], g["t0"] - I2
E = x*x + y*y + k*k/4
# (a)
rest = red(rows["c21"] - 4*D(E)/3)
print("(a) c21 - (4/3)E' =", rest)
assert rest == -g["B10"]/3
# (b)
c20 = rows["c20"]
assert c20.derivative("F2_1") == 2*k/3
rem = red(c20 - 2*k/3*(g["F2_1"] - x*g["F2_0"]))
assert all(rem.degrees()[names.index(f"F2_{i}")] == 0 for i in range(LEV))
print("(b) c20 = (2k/3)(f2' - x f2) +", len(rem), "terms free of f2")
f2p = red(-rem*L*3/2 + x*g["F2_0"])            # f2' on {c20 = 0}
assert red(c20.compose(*[f2p if v == "F2_1" else g[v] for v in names])) == 0


def elim(f):
    while True:
        deg = dict(zip(names, f.degrees()))
        tops = [i for i in range(1, LEV) if deg[f"F2_{i}"] > 0]
        if not tops:
            return f
        t = max(tops)
        img = f2p
        for _ in range(t - 1):
            img = D(img)
        f = red(f.compose(*[img if v == f"F2_{t}" else g[v] for v in names]))


red_rows = {}
for key in ("c31", "c32"):
    raw = rows[key]
    used = sorted({v for v, e in zip(names, raw.degrees()) if e > 0 and v.startswith("F")})
    red_rows[key] = elim(raw)
    left = [v for v, e in zip(names, red_rows[key].degrees()) if e > 0 and v.startswith("F")]
    print(f"(b) raw {key} reads {used}; after eliminating f2: {len(red_rows[key])} terms, f-jets left: {left}")
    assert not left
axis_used = sorted({v for key in red_rows for v, e in zip(names, red_rows[key].degrees()) if e > 0
                    and (v[0] in "xt" and v[1:].isdigit())}, key=lambda t: (t[0], int(t[1:])))
print("    reduced c31, c32 read axis jets", axis_used)

# constants of M294 result.md §2 step 5 (in the referee's beta names: B2c = (a20-a02)/2, B2d = a11/2)
B10, B01 = g["B10"], g["B01"]
B2c, B2d = (g["a20"] - g["a02"])/2, g["a11"]/2
b11, b02 = g["b11"], g["b02"]
lam = 2*I2
Cc = 2*I2 + B01/2
p0, p1, p2, p3 = fmpq(0), j2/4, fmpq(0), 3*j2/4
alpha = (B01*b02 + 2*B2d + 4*I4)/4
beta = (3*B01*b11 - 8*B10 + 12*B2c)/24


def chart(kind):
    """Ring and derivation for one chart of {E' = 0}; returns (ctx, gens, D, image of R's generators)."""
    nm = [v for v in names if not (v[0] in "xt" and v[1:].isdigit())] + ["X", "Y", "Xi", "Yi"] \
        + [f"j{i}" for i in range(1, LEV)]
    C = fmpq_mpoly_ctx.get(nm, Ordering.lex)
    h = dict(zip(nm, C.gens()))
    K, Lc = h["k"], h["L"]
    X, Y = h["X"], h["Y"]
    rules = [K*Lc - 1, (Y*h["Yi"] - 1) if kind == "y" else (X*h["Xi"] - 1)]

    def rd(f):
        for rule in rules:
            f = f % rule
        return f
    dd = {"k": K*X, "L": -Lc*X, "s": rd(-2*Y*Lc**2)}
    if kind == "y":            # free jets j_i = x^(i); y' from E' = 0
        dd["X"] = h["j1"]
        for i in range(1, LEV - 1):
            dd[f"j{i}"] = h[f"j{i+1}"]
        yp = rd(-X*(h["j1"] + K*K/4)*h["Yi"])
        dd["Y"] = yp
        dd["Yi"] = rd(-h["Yi"]**2*yp)
    else:                      # free jets j_i = y^(i); x' from E' = 0
        dd["Y"] = h["j1"]
        for i in range(1, LEV - 1):
            dd[f"j{i}"] = h[f"j{i+1}"]
        xp = rd(-Y*h["j1"]*h["Xi"] - K*K/4)
        dd["X"] = xp
        dd["Xi"] = rd(-h["Xi"]**2*xp)

    def Dc(f):
        deg = dict(zip(nm, f.degrees()))
        assert deg[f"j{LEV-1}"] <= 0
        return rd(sum((f.derivative(v)*e for v, e in dd.items() if deg[v] > 0), C.constant(0)))
    Ec = X*X + Y*Y + K*K/4
    assert Dc(Ec) == 0, "chart does not preserve E"
    # images of x_i = (log k)^(i+1) and t_i = tau^(i)
    img = {}
    cx, cy = X, Y + h["I2"]
    for i in range(LEV - 4):
        img[f"x{i}"], img[f"t{i}"] = cx, cy
        cx, cy = Dc(cx), Dc(cy)
    for i in range(LEV - 4, LEV):
        img[f"x{i}"] = img[f"t{i}"] = None
    return C, h, Dc, rd, img


def check(kind):
    C, h, Dc, rd, img = chart(kind)

    def to_chart(f):
        vals = []
        for v in names:
            if v[0] in "xt" and v[1:].isdigit():
                assert img[v] is not None or f.degrees()[names.index(v)] <= 0
                vals.append(img[v] if img[v] is not None else C.constant(0))
            else:
                vals.append(h[v])
        return rd(f.compose(*vals))
    K, Lc, X, Y = h["k"], h["L"], h["X"], h["Y"]
    w, wi = K*K, Lc*Lc
    m = -h["s"]
    tc = lambda f: to_chart(R.constant(0) + f)   # constants written in R
    r_ = X*X + Y*Y
    Ec = r_ + w/4
    Sx = rd(X*Dc(Y) - Y*Dc(X) + (Ec + r_)*Y)
    a = Dc(Sx)
    gg = 2*Ec*Ec - tc(lam)**2*Ec/2
    M1 = rd(Dc(a) - w*(tc(p1) + 2*tc(p2)*m + tc(p3)*(m*m + wi*wi)) + tc(alpha))
    Gx = rd(gg + w*w/16 - (Dc(X) - 2*Y*Y)**2 - (Dc(Y) + 2*X*Y)**2 - tc(lam)*Sx)
    Tx = rd(Gx*wi - tc(Cc)*Y - m*a)
    M2 = rd(Dc(Tx) - w*(tc(p0) + 2*tc(p1)*m + tc(p2)*(m*m + wi*wi)) + tc(beta))
    F1 = rd(to_chart(red_rows["c32"]) + M1)
    F2 = rd(to_chart(red_rows["c31"]) + 2*M2)
    print(f"(c) {kind}-chart: c32 + M1 -> {len(F1)} terms, c31 + 2 M2 -> {len(F2)} terms")
    assert F1 == 0 and F2 == 0


check("y")
check("x")
# (d) flat: x = y = 0 identically
vals = []
for v in names:
    if v[0] == "x" and v[1:].isdigit():
        vals.append(R.constant(0))
    elif v[0] == "t" and v[1:].isdigit():
        vals.append(I2 if v == "t0" else R.constant(0))
    else:
        vals.append(g[v])
w = k*k
m = -s
M1f = -w*(p1 + p3*(m*m + L**4)) + alpha             # S = 0 there, w and m constant
M2f = -w*(2*p1*m) + beta                            # T = G/w constant there
F1f = red(red_rows["c32"].compose(*vals) + M1f)
F2f = red(red_rows["c31"].compose(*vals) + 2*M2f)
print("(d) x = y = 0: c32 + M1 =", F1f, "; c31 + 2 M2 =", F2f)
assert F1f == 0 and F2f == 0
print("PASS: on the referee's rows, c21 = (4/3)E' - B10/3, and wherever E' = 0: c32 = -M1, c31 = -2 M2 "
      "(68049543's system), after eliminating f2 by c20")
