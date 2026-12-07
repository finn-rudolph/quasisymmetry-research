"""M154 second derivation, validation of the chart engine at h_F = argv[1] (0 or 1): all thirteen wall faces of the
first test's engine (h = 0: swarm/M154/brief/faces_h0.txt; h = 1: swarm/X83/brief/vwall_faces.txt, X83's faces,
byte-identical to swarm/M154/brief/faces_h1.txt) rebuilt from the chart layers (chartlayers_h<h>.txt) by the fixed
formulas found at h = 0:
  C3 = 8 f(E1);  W11 = (8(4B+1) f(E1) - 512 f(E2))/B;  W30 = 2 f(R1);  W31 = layer 3 of (T^2 R2 - R1);
  H30 = (4/3) f(R0) + (B/2)(C3 + W11);  H32 = -(C3 + W11)/2;
  H31 = dW11/2 + (4X - 2L - 2P) C3 + (X + P/2) W11;  H33 = -dW11/6 + (X/3 - L/3 - P/6) W11   (d = residue derivation)
  H4v = sum_j [s^v](1+s)^j (1-s)^(4-j) (layer 2 (v even) or layer 3 (v odd) of T^(2j) R_{3+j}) / A^(0, 1, 2, 1, 4 for v = 0..4).
Prints the difference of each rebuilt face and the engine's face (0 = identical polynomial)."""
import sys
from pathlib import Path
import sympy as sp

hv = int(sys.argv[1])
X, L, u, du, A, P, v, dv, B, bb = sp.symbols("X L u du A P v dv B b")
src = "swarm/M154/brief/faces_h0.txt" if hv == 0 else "swarm/X83/brief/vwall_faces.txt"
eng = {k: sp.sympify(e) for k, e in (ln.split("|") for ln in Path(src).read_text().splitlines())}
lay = {}
for ln in Path(f"swarm/M154/lane/second/chartlayers_h{hv}.txt").read_text().splitlines():
    n, k, te, pp = ln.split("|")
    lay[(n, int(k))] = sp.sympify(pp)


def toB(f, apow):
    g = sp.expand(sp.expand(f / A**apow).subs(A, sp.sqrt(B)))
    assert not g.has(sp.sqrt(B)) and not g.has(A), "A-parity"
    return g


def polar(j, vv, n=4):
    s = sp.Symbol("s")
    return int(sp.Poly(sp.expand((1 + s)**j * (1 - s)**(n - j)), s).coeff_monomial(s**vv))


chain = {X: hv - X**2, L: u, u: du, P: v, v: dv, B: B * (2 * P - L)}
def d(f): return sp.expand(sum(sp.diff(f, k) * w for k, w in chain.items()))
own = {}
e1, e2, r0 = toB(lay[("E1_A", 0)], 0), toB(lay[("E2_De", 0)], 1), toB(lay[("R0_Xi", 0)], 0)
own["C3"] = sp.expand(8 * e1)
own["L4_W11"] = sp.expand(sp.cancel((8 * (4 * B + 1) * e1 - 512 * e2) / B))
own["W30"] = sp.expand(2 * toB(lay[("R1_W12", 0)], 1))
assert sp.expand(lay[("R1_W12", 0)] - lay[("R2_W21", 0)]) == 0
own["W31"] = toB(lay[("R2_W21", 1)] - lay[("R1_W12", 1)], 0)
own["H30"] = sp.expand(sp.Rational(4, 3) * r0 + B / 2 * (own["C3"] + own["L4_W11"]))
own["H32"] = sp.expand(-(own["C3"] + own["L4_W11"]) / 2)
own["H31"] = sp.expand(d(own["L4_W11"]) / 2 + (4 * X - 2 * L - 2 * P) * own["C3"] + (X + P / 2) * own["L4_W11"])
own["H33"] = sp.expand(-d(own["L4_W11"]) / 6 + (X / 3 - L / 3 - P / 6) * own["L4_W11"])
rows = ["R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"]
for vv in range(5):
    comb = sum(polar(j, vv) * lay[(rows[j], vv % 2)] for j in range(5))
    if vv % 2 == 1:
        assert sp.expand(sum(polar(j, vv) * lay[(rows[j], 0)] for j in range(5))) == 0, "layer 2 of the odd polarization"
    own[f"H4{vv}"] = toB(comb, {0: 0, 1: 1, 2: 2, 3: 1, 4: 4}[vv])   # the engine divides by the lowest power of A
bad = 0
for k in ["C3", "L4_W11", "W30", "W31"] + [f"H3{i}" for i in range(4)] + [f"H4{i}" for i in range(5)]:
    diff = sp.expand(own[k] - eng[k])
    print(f"h_F = {hv}: rebuilt {k} - engine {k} = {diff if len(str(diff)) < 200 else str(diff)[:200] + ' ...'}")
    bad += diff != 0
print(f"h_F = {hv}: {13 - bad} of 13 faces identical")
