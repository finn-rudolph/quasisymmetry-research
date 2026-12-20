"""M309. The residual odd line of the strict P6/P7 fibres is the orbit of the Boozer gauge theta_B -> theta_B + t1 q
(X162 disk.md §1: flux translations theta~ = theta + t(psi) keep the Boozer form; beta~ = beta - I t').
In disk coordinates the new point (u~, v~) is (u, v) rotated by alpha = t1 q, so every disk function F(u, v)
becomes F~ = F - t1 q R F + O(t1^2 q^2 F)  (R = d_theta); through degree 4 the first order is exact.
Applied to b = 1 + u + b_2 + ... and to the binormal component Y = v + Y_2 + ... (k = 1, sigma = 0):
   d c21 = d c03 = t1,  d f3 = -t1  (from R u = -v, R v = u),
   d e31 = d e13 = 2 t1 (b20 - b02),  d f4 = -t1 [u^2-coefficient of R Y_2] = -t1 y11,   y11 = uv-coefficient of Y_2.
Y_2 on the strict fibre is taken from the engine (X87 Geometry, rows.py setup).  Check: the orbit through the
symmetric point (all odd data 0) satisfies the strict P6 relations c21 = c03 = -f3 and the strict P7 relations
e31 = e13 = 4 f3 (b20 - 1), f4 = -f3 (2 b20 - 1) (solve.txt), identically in t1.
Usage (repo root): swarm/sw run M309 swarm/M309/gauge.py
"""
import sys
import sympy as sp
sys.path.insert(0, "swarm/M309/review/rerun")
import boozer6 as B  # noqa: E402

u, v, t1, b20 = sp.symbols("u v t1 b20")
Rop = lambda f: sp.expand(u*sp.diff(f, v) - v*sp.diff(f, u))
q = u*u + v*v

# Y_2 from the engine on the strict P5 fibre (k = 1, sigma = 0, constant data, f2 = b11 = 0, b02 = 3 b20 - 2)
r = B.AxisRing(["k", "L", "s", "F2_0", "F2_1", "F2_2", "F2_3", "B10", "B01", "a20", "a11", "a02"])
g = r.g
r.rules = [g["k"] - 1, g["L"] - 1]
r.derivatives.update(s=2*g["I2"]*g["L"]**2)
r.derivatives.update(F2_0=g["F2_1"], F2_1=g["F2_2"], F2_2=g["F2_3"])
r.last_jets.append("F2_3")
r.tau = r.zero
r.k, r.ki, r.sigma = g["k"], g["L"], r.zero


class Src:
    def __init__(self):
        c = {nm: g[nm] for nm in B.PROFILES}
        uu, vv, z = r.u, r.v, r.zero
        Bs = {0: r.one, 1: uu, 2: c["b20"]*uu**2 + c["b11"]*uu*vv + c["b02"]*vv**2}
        B2 = {d: B.series(r, Bs, Bs, d) for d in range(3)}
        inv = {0: r.one}
        for d in (1, 2):
            inv[d] = r.red(-sum((B2[j]*inv[d - j] for j in range(1, d + 1)), z))
        self.io = {2: c["j2"]*r.q}
        G = {0: r.one}
        self.S = {d: B.series(r, G, inv, d) for d in range(3)}
        self.beta = {0: z, 1: g["B10"]*uu + g["B01"]*vv}
        self.IS = {d: z for d in range(4)}
        self.GS = {d: B.series(r, G, self.S, d) for d in range(3)}
        self.betaS = {d: B.series(r, self.beta, self.S, d) for d in range(2)}


geo = B.Geometry(r, Src())
X2, Y2, Z2 = geo.shape(2)
Y2 = sp.sympify(str(Y2).replace("^", "**"), locals={nm: sp.Symbol(nm) for nm in r.names})
fib = {sp.Symbol("b11"): 0, sp.Symbol("b02"): 3*b20 - 2, sp.Symbol("b20"): b20, sp.Symbol("u"): u,
       sp.Symbol("v"): v}
Y2 = sp.expand(Y2.subs(fib))
print("engine: binormal Y_2 on the strict fibre (f2 = 0) =", sp.factor(Y2))
y11 = sp.Poly(Y2, u, v).coeff_monomial(u*v)
b02 = 3*b20 - 2
# the orbit through the symmetric point, first order in t1 (exact through degree 4)
d_b3 = sp.expand(-t1*q*Rop(u))
d_b4 = sp.expand(-t1*q*Rop(b20*u*u + b02*v*v))
d_Y3 = sp.expand(-t1*q*Rop(v))
d_Y4 = sp.expand(-t1*q*Rop(Y2))
co = lambda e, m, n: sp.Poly(e, u, v).coeff_monomial(u**m*v**n) if e != 0 else 0
orb = {"c21": co(d_b3, 2, 1), "c03": co(d_b3, 0, 3), "c30": co(d_b3, 3, 0), "c12": co(d_b3, 1, 2),
       "f3": co(d_Y3, 3, 0), "e31": co(d_b4, 3, 1), "e13": co(d_b4, 1, 3), "e40": co(d_b4, 4, 0),
       "e22": co(d_b4, 2, 2), "e04": co(d_b4, 0, 4), "f4": co(d_Y4, 4, 0)}
print("orbit tangent:", {k_: sp.factor(v_) for k_, v_ in orb.items()})
rel = {"c21 + f3": orb["c21"] + orb["f3"], "c03 + f3": orb["c03"] + orb["f3"],
       "e31 - 4 f3 (b20 - 1)": orb["e31"] - 4*orb["f3"]*(b20 - 1),
       "e13 - 4 f3 (b20 - 1)": orb["e13"] - 4*orb["f3"]*(b20 - 1),
       "f4 + f3 (2 b20 - 1)": orb["f4"] + orb["f3"]*(2*b20 - 1),
       "even data unchanged": orb["c30"]**2 + orb["c12"]**2 + orb["e40"]**2 + orb["e22"]**2 + orb["e04"]**2}
ok = True
for nm, val in rel.items():
    z_ = sp.expand(val) == 0
    ok &= z_
    print(f"   {nm} = {sp.expand(val)}: {'0' if z_ else 'NONZERO'}")
# t2: theta_B -> theta_B + t2 q^2 at t1 = 0 (gauge f3 = 0).  Through degree 5 only b_1 = u and Y_1 = v move.
t2 = sp.Symbol("t2")
d_b5 = sp.expand(-t2*q*q*Rop(u))
d_Y5 = sp.expand(-t2*q*q*Rop(v))
orb2 = {"g41": co(d_b5, 4, 1), "g23": co(d_b5, 2, 3), "g05": co(d_b5, 0, 5), "g50": co(d_b5, 5, 0),
        "g32": co(d_b5, 3, 2), "g14": co(d_b5, 1, 4), "f5": co(d_Y5, 5, 0)}
print("t2 orbit tangent:", orb2)
rel2 = {"g41 + f5": orb2["g41"] + orb2["f5"], "g23 + 2 f5": orb2["g23"] + 2*orb2["f5"],
        "g05 + f5": orb2["g05"] + orb2["f5"], "even b_5 unchanged": orb2["g50"]**2 + orb2["g32"]**2 + orb2["g14"]**2}
for nm, val in rel2.items():
    z_ = sp.expand(val) == 0
    ok &= z_
    print(f"   {nm} = {sp.expand(val)}: {'0' if z_ else 'NONZERO'}")
print("   (strict P8, solve8.txt: g41 = g05 = -f5, g23 = -2 f5)")
print("PASS gauge: the odd lines of the strict P6/P7 (t1) and P8 (t2) fibres are gauge orbits of the up-down"
      " symmetric point" if ok else "FAIL gauge")
