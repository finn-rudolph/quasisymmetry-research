"""M294. Second check of Theorem A step 5 (theorem1.py uses sympy on X156's h-chart).

Here: flint only, no chart.  With x = P0, y = T0 - I2, w = k^2, E = x^2 + y^2 + w/4 as a POLYNOMIAL, build X156's
M1, M2 (g = 2E^2 - lam^2 E/2 as a polynomial too) and F1 = c32 + M1, F2 = c31 + 2 M2 (c31, c32 after eliminating
f_2 by c20).  Then pseudo-divide by E''' w.r.t. P3, by E'' w.r.t. P2, by E' w.r.t. P1 (each E^(j) is
2x P_j + 2y T_j + lower), and also, separately, w.r.t. T3, T2, T1 (leading coefficient 2y).  Zero remainders give
    (2x)^a F = sum_j l_j E^(j),   (2y)^b F = sum_j l'_j E^(j)
exactly, so F = 0 wherever E' == 0 and (x, y) != 0; on the interior of {x = y = 0} F = 0 is checked directly.
"""
import json
import math
from flint import fmpq_mpoly_ctx, fmpq_mpoly, fmpq

d = json.load(open("scratch/M294_ref/free0_rows.json"))
names = d.pop("names")
ring = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ring.gens()))
zero = ring.constant(0)
k, ki, sg = g["k"], g["ki"], g["sg"]
rows = {key: fmpq_mpoly(val, ring) for key, val in d.items()}
rates = {"k": k*g["P0"], "ki": -ki*g["P0"], "sg": 2*(g["I2"] - g["T0"])*ki**2}
for s in names:
    if s[0] in "PT" and s[1:].isdigit() and f"{s[0]}{int(s[1:]) + 1}" in g:
        rates[s] = g[f"{s[0]}{int(s[1:]) + 1}"]
    if s.startswith("F") and s + "p" in g:
        rates[s] = g[s + "p"]


def red(f):
    return f % (k*ki - 1)


def D(f):
    deg = dict(zip(names, f.degrees()))
    return red(sum((f.derivative(s)*r for s, r in rates.items() if deg[s] > 0), zero))


# eliminate f_2 with c20 (pivot 2k/3), as in theorem1.py, by a different route: substitute F2' and its
# derivatives one at a time from the top
c20 = rows["c20"]
assert c20.derivative("F2p") == fmpq(2, 3)*k
Fp = red(-(c20 - fmpq(2, 3)*k*g["F2p"])*ki*fmpq(3, 2))       # F2' as a polynomial in F2 and the axis


def elim_F2(f):
    for _ in range(12):
        deg = dict(zip(names, f.degrees()))
        top = max((len(s) - 2 for s in names if s.startswith("F2p") and deg[s] > 0), default=0)
        if top == 0:
            return f
        img = Fp
        for _ in range(top - 1):
            img = D(img)
        # img is D^(top-1) F2' with lower F2-derivatives inside; substitute the top one
        f = red(f.compose(*[img if s == "F2" + "p"*top else g[s] for s in names]))
    raise RuntimeError


c31, c32 = elim_F2(rows["c31"]), elim_F2(rows["c32"])
for f in (c31, c32):
    assert all(e == 0 for s, e in zip(names, f.degrees()) if s.startswith("F"))
I2, I4, j2, B10, B01, B2c, B2d, b11, b02 = (g[s] for s in "I2 I4 j2 B10 B01 B2c B2d b11 b02".split())
x, y = g["P0"], g["T0"] - I2
w = k*k
r = x*x + y*y
E = r + w/4
m = -sg
lam = 2*I2
C = 2*I2 + B01/2
gg = 2*E*E - lam*lam*E/2
p1, p3 = j2/4, 3*j2/4
alpha = (B01*b02 + 2*B2d + 4*I4)/4
beta = (3*B01*b11 - 8*B10 + 12*B2c)/24
S = red(x*D(y) - y*D(x) + (E + r)*y)
a = D(S)
M1 = red(D(a) - w*(p1 + p3*(m*m + ki**4)) + alpha)
G = red(gg + w*w/16 - (D(x) - 2*y*y)**2 - (D(y) + 2*x*y)**2 - lam*S)
T = red(G*ki*ki - C*y - m*a)
M2 = red(D(T) - w*(2*p1*m) + beta)
F1, F2 = red(c32 + M1), red(c31 + 2*M2)
E1 = D(E)
E2 = D(E1)
E3 = D(E2)
Es = {1: E1, 2: E2, 3: E3}
for j in (1, 2, 3):
    assert Es[j].derivative(f"P{j}") == 2*x and Es[j].derivative(f"T{j}") == 2*y


def pseudo(f, var_prefix, lead):
    """eliminate var_prefix3, 2, 1 by E''', E'', E' (leading coefficient `lead` = 2x or 2y); return remainder and
    the total power of lead used."""
    power = 0
    for j in (3, 2, 1):
        v = f"{var_prefix}{j}"
        while True:
            dd = dict(zip(names, f.degrees()))[v]
            if dd <= 0:
                break
            # leading coefficient in v
            h = f
            for _ in range(dd):
                h = h.derivative(v)
            lc = h*fmpq(1, math.factorial(dd))
            assert all(e == 0 for s, e in zip(names, lc.degrees()) if s == v)
            f = red(lead*f - lc*g[v]**(dd - 1)*Es[j])
            power += 1
    return f, power


for name, F in (("c32 + M1", F1), ("c31 + 2 M2", F2)):
    print(f"{name}: {len(F)} terms before reduction (not an identity by itself)")
    for pre, lead in (("P", 2*x), ("T", 2*y)):
        rem, pw = pseudo(F, pre, lead)
        print(f"{name}: (2{'x' if pre == 'P' else 'y'})^{pw} F mod (E', E'', E''') eliminating {pre}3,{pre}2,{pre}1:"
              f" remainder {'0' if rem == 0 else 'NONZERO (' + str(len(rem)) + ' terms)'}")
        assert rem == 0
    # interior of {x = y = 0}: all P_i = 0, T_0 = I2, T_i = 0 (i >= 1)
    flat = {s: 0 for s in names if s[0] in "PT" and s[1:].isdigit() and not s == "T0"}
    flat["T0"] = None
    vals = [zero if (s in flat and s != "T0") else (I2 if s == "T0" else g[s]) for s in names]
    assert red(F.compose(*vals)) == 0
    print(f"{name}: = 0 on x = y = 0 (all derivatives)")
print("PASS cert1: theorem1's identities hold modulo E', E'', E''' (pseudo-division certificates, exact)")
