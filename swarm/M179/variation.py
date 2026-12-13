"""First variations of Ric, Q2 and the signed rows at the fast pole, from the symbolic-jet series (no pivots).

For each d, the coefficient of X_d, L_d, Z_d in [t^d](t^w R) (w = X87's weight) is read off the exact series
computed with all jets symbolic.  At degree d these coefficients can only involve degree-0 data (X0, L0 = J/(2nu),
Z0); the script checks that.  A first variation is a polynomial in d of degree at most the highest number of E's on
one factor (Q2: 2, signed rows with R3: 3), so its values at d = 1..8 determine it; the script interpolates a
polynomial of degree <= 4 on d = 1..5 and checks it at d = 6, 7, 8, then compares with X87's formulas.

Run: swarm/M179/run.sh swarm/M179/variation.py
"""
import sys
from fractions import Fraction

sys.path.insert(0, "swarm/M23")
from chart import Chart, FastState, m23_jets, pullback  # noqa: E402
import signed  # noqa: E402
from m23rows import build  # noqa: E402

D = 8
E, rows = build((2, 3))
S, num, Q2s, info = signed.build(E, rows["Q2"], rows["C32"])
ch = Chart(D)
st = FastState(ch)
g = ch.g
scal = {"nu": "nu", "nui": "ni"}
scal.update({c: c for c in E.cnames})
sscal = {"nu": "nu", "ni": "ni", "Js": "Js"}
sscal.update({c: c for c in E.cnames})
_, q2, top = pullback(ch, rows["Q2"], m23_jets(ch, st), scal)
assert top == 4
Wn, ser, _ = pullback(ch, num, signed.jets(ch, st), sscal)
iJ = ch.idx["Js"]
re = [ch.red(c.coefficient_of(iJ, 0)) for c in ser]
im = [ch.red(c.coefficient_of(iJ, 1)) for c in ser]
ric = st.ric()
rowsets = {"Ric": (ric, 0), "Q2": (q2, 0), "C32r": (re, Wn - 7), "C32i": (im, Wn - 8)}
print("signed formal weight", Wn, "(X87: C32r 7, C32i 8)")
# denominators: N(R) and N(q) for both signs have constant term L0
sj = signed.jets(ch, st)
NR = sj["R0"][1][0]
print("N(R)[t^0] =", NR, " (independent of Js: both signed denominators R, q have leading term L0 = J ni/2)")

data = {}
for name, (series, gap) in rowsets.items():
    for d in range(1, D + 1 - gap):
        c = series[d + gap]
        for v in "XLZ":
            i = ch.idx[f"{v}{d}"]
            lin = ch.red(c.coefficient_of(i, 1)) if c.degrees()[i] > 0 else ch.zero
            assert c.degrees()[i] <= 1
            used = {n for n, e in zip(ch.names, lin.degrees()) if e > 0}
            assert used <= {"J", "nu", "ni", "X0", "Z0"}, (name, d, v, used)
            data[name, v, d] = lin


def lagrange(points, x):
    """value at x of the interpolating polynomial through points [(d, poly)]."""
    tot = ch.zero
    for i, (di, yi) in enumerate(points):
        w = Fraction(1)
        for j, (dj, _) in enumerate(points):
            if j != i:
                w *= Fraction(x - dj, di - dj)
        tot = tot + yi * w
    return ch.red(tot)


nu, ni, J, Z0 = g["nu"], g["ni"], g["J"], g["Z0"]
claims = {("Q2", "X"): lambda d: ch.zero,
          ("Q2", "L"): lambda d: ch.red(-J * nu * (d - 2) * (d - 1) / 3),
          ("Q2", "Z"): lambda d: ch.zero,
          ("C32r", "X"): lambda d: ch.zero,
          ("C32r", "L"): lambda d: ch.red(-Z0 * (d - 2) * (d * d - 8 * d + 4) * ni / 32),
          ("C32r", "Z"): lambda d: ch.red(-J * d * (d - 3) * (d - 2) * ni ** 2 / 128),
          ("Ric", "X"): lambda d: ch.red(-d * J * ni / 2)}
for name in rowsets:
    dmax = max(d for (n, v, d) in data if n == name)
    for v in "XLZ":
        pts = [(d, data[name, v, d]) for d in range(1, 6)]
        ok_interp = all(lagrange(pts, d) == data[name, v, d] for d in range(6, dmax + 1))
        claim = claims.get((name, v))
        agree = None if claim is None else all(claim(d) == data[name, v, d] for d in range(1, dmax + 1))
        print(f"{name:5s} d{v}: degree<=4 interpolation on d=1..5 reproduces d=6..{dmax}: {ok_interp};",
              "X87 formula:", {None: "n/a", True: "AGREES at every d", False: "DIFFERS"}[agree])
        print("       values d=1..%d:" % dmax, [str(data[name, v, d]) for d in range(1, dmax + 1)])
print("VARIATIONS_DONE")
