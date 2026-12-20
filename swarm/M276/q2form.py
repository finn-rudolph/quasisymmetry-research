"""M276. The row Q2 as a second-order linear equation for the strain norm G = p^2 + Y^2, driven by the first pair,
and the way the pairs enter the six P5 rows.  Exact (python-flint), rows from X162/cartesian.py.

Run from the repository root:  swarm/sw run M276 swarm/M276/q2form.py
Checked identity (K = k^2, G' = D G, theta' G = p Y' - Y p'):
  Q2 = (4/3) G'' - ((8/3) p + (2/3) x) G'
       + G [ (8/3) n^2/K^2 + (2/3) n^2 - (4/3) x p - 4 n Y/K - (8/3) n I2/K ]
       - (4/3) (n/K) (p Y' - Y p')
       + (4/3) I2^2 (n Y/K + x p) - (2/3) n^2 I2^2 + (2/3) K (p' - 3 x p)
       + Prof + (2/3) (n b + p a),
with Prof affine in (p, Y) and free of derivatives (listed below).
Nothing is written to disk.
"""
import sys
from fractions import Fraction as Fr

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402

R = C.ring
g = dict(zip(C.names, R.gens()))
k, ki, n, x = g["k"], g["ki"], g["nu"], g["x"]
p, p1, p2 = g["P0"], g["P1"], g["P2"]
Y, Y1, Y2 = g["T0"], g["T1"], g["T2"]
b20, b11, b02, pp, I2, a, b = (g[s] for s in "b20 b11 b02 pp I2 a b".split())


def q(num, den=1):
    return R.constant(1)*Fr(num, den).numerator/Fr(num, den).denominator


rows = C.raw(top=4, plateau=True)
G = p*p + Y*Y
G1 = 2*(p*p1 + Y*Y1)
G2 = 2*(p1*p1 + Y1*Y1 + p*p2 + Y*Y2)
K, Ki = k*k, ki*ki
prof = (q(2, 3)*K*n*n*b20 - q(4, 3)*K*n*n*b02 - q(1, 3)*K*n*n*pp - q(1, 3)*K*n*n + 2*K*n*x*b11
        - q(4, 3)*K*x*x*b20 + q(2, 3)*K*x*x*b02 - q(1, 3)*K*x*x*pp + q(2, 3)*K*x*x
        - q(4, 3)*Ki*n*n*b20 + q(2, 3)*Ki*n*n*b02 - q(1, 3)*Ki*n*n*pp + q(2, 3)*Ki*n*n
        - 4*Ki*n*p*b11 + q(16, 3)*n*Y*b20 - q(8, 3)*n*Y*b02 + q(4, 3)*n*Y*pp - 4*n*Y + 4*x*Y*b11
        + q(4, 3)*n*I2 - q(2, 3)*pp)
form = (q(4, 3)*G2 - (q(8, 3)*p + q(2, 3)*x)*G1
        + G*(q(8, 3)*n*n*Ki*Ki + q(2, 3)*n*n - q(4, 3)*x*p - 4*n*Ki*Y - q(8, 3)*n*Ki*I2)
        - q(4, 3)*n*Ki*(p*Y1 - Y*p1)
        + q(4, 3)*I2*I2*(n*Ki*Y + x*p) - q(2, 3)*n*n*I2*I2 + q(2, 3)*K*(p1 - 3*x*p)
        + prof + q(2, 3)*(n*b + p*a))
ok = (form - rows["Q2"]) == 0
print("Q2 = G-form:", "PASS" if ok else "FAIL")

# how the pairs enter the six rows: degree of each row in each pair variable
pairs = "a b c d a3 b3 c3 d3".split()
for s in ("Q2", "C32", "Q3", "C43", "C42", "Q4"):
    degs = dict(zip(C.names, rows[s].degrees()))
    print("row", s, "degrees in", " ".join("%s:%d" % (v, degs.get(v, 0)) for v in pairs))

# the second pair in C32: exactly -d/2, and no c
f = rows["C32"]
i_c, i_d = C.names.index("c"), C.names.index("d")
with_d = {m: co for m, co in zip(f.monoms(), f.coeffs()) if m[i_d] or m[i_c]}
only = (R.from_dict(with_d) + g["d"]/2) == 0
print("C32 contains the second pair exactly as -d/2:", "PASS" if only else "FAIL", "| terms with c or d:",
      R.from_dict(with_d))
ok = ok and only

# the terms through which the second pair and the cubic pairs enter Q3 and the P5 rows
for s in ("Q3", "C43", "C42", "Q4"):
    f = rows[s]
    for v in ("c", "d", "a3", "b3", "c3", "d3"):
        i = C.names.index(v)
        part = {m: co for m, co in zip(f.monoms(), f.coeffs()) if m[i]}
        if part:
            txt = str(R.from_dict(part))
            print("row", s, "terms with", v, "(%d):" % len(part), txt if len(txt) < 700 else txt[:700] + " ...")

# Elimination of the cubic pairs from the three P5 rows, with the four coefficients printed above:
#   C43 = C43o + U,  C42 = C42o + V,  Q4 = Q4o + W,  where
#   U = -a3/5 + 3 c3/5,  V = b3/5 - 9 d3/5,  W = (2/5) p a3 + (4/5) n b3 + (18/5) p c3 + (36/5) n d3.
# Claim, for all rotating pairs (D2, D3 = second and third derivative):
#   D U = n V,   (D^2 + n^2)(D^2 + 9 n^2) U = 0,   W = -p (3 U + D2 U / n^2) + 5 D U + D3 U / n^2.
import sympy as sp  # noqa: E402

l, nn, pf, A1, A2, C1, C2 = sp.symbols("l n p A1 A2 C1 C2")
a3 = A1*sp.cos(nn*l) + A2*sp.sin(nn*l)
b3 = -sp.diff(a3, l)/nn
c3 = C1*sp.cos(3*nn*l) + C2*sp.sin(3*nn*l)
d3 = -sp.diff(c3, l)/(3*nn)
U = -a3/5 + 3*c3/5
V = b3/5 - 9*d3/5
W = sp.Rational(2, 5)*pf*a3 + sp.Rational(4, 5)*nn*b3 + sp.Rational(18, 5)*pf*c3 + sp.Rational(36, 5)*nn*d3
e1 = sp.simplify(sp.diff(U, l) - nn*V)
e2 = sp.simplify(sp.diff(U, l, 4) + 10*nn**2*sp.diff(U, l, 2) + 9*nn**4*U)
e3 = sp.simplify(W + pf*(3*U + sp.diff(U, l, 2)/nn**2) - (5*sp.diff(U, l) + sp.diff(U, l, 3)/nn**2))
elim = (e1 == 0 and e2 == 0 and e3 == 0)
print("cubic pairs: D U = n V; (D^2+n^2)(D^2+9n^2) U = 0; W = -p(3U + D2U/n^2) + 5DU + D3U/n^2:",
      "PASS" if elim else "FAIL")
ok = ok and elim
print("PASS" if ok else "FAIL")
