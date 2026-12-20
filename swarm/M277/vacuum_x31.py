"""M277. Vacuum slice (pp = I2 = I4 = 0) of X31's P4 component, exact elimination + real roots.

Run: swarm/sw run M277 swarm/M277/vacuum_x31.py > swarm/M277/vacuum_x31.txt
Unknowns (A, nu, om) after J = (om - nu) A (I2 = 0).  Put om = s nu, N = nu^2.
  pp = 0  <=>  N = A (5 - 4s) / (2 (A^4 - 1)(1 - s)^2 (3 - 2s))
  H / nu and I4 / nu^2 are polynomials in (N, s, A).
"""
import json
import sympy as sp
import mpmath as mp

A, J, nu, om, s, N = sp.symbols("A J nu om s N")
data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
f = {k: sp.sympify(v) for blk in ("Q2", "Q3") for k, v in data[blk].items()}
H = sp.fraction(sp.together(sp.sympify(data["residuals"][0])))[0]
pp = sp.fraction(sp.together(f["pp"]))[0]
I4 = sp.fraction(sp.together(f["I4"]))[0]
sub = {J: (om - nu) * A}
Hv, ppv, I4v = [sp.expand(e.subs(sub).subs(om, s * nu)) for e in (H, pp, I4)]


def in_N(e):
    e = sp.factor_list(e)
    out = 1
    for a, b in e[1]:
        if a == nu:
            continue
        out *= a ** b
    p = sp.Poly(sp.expand(out), nu)
    assert all(m[0] % 2 == 0 for m in p.monoms()), "not even in nu"
    return sp.expand(sum(c * N ** (m[0] // 2) for m, c in zip(p.monoms(), p.coeffs())))


Hn, ppn, I4n = in_N(Hv), in_N(ppv), in_N(I4v)
print("pp/nu^2 =", sp.factor(ppn))
Nsol = sp.solve(ppn, N)
assert len(Nsol) == 1
Nsol = sp.factor(Nsol[0])
print("N = nu^2 =", Nsol)
h = sp.factor(sp.fraction(sp.together(Hn.subs(N, Nsol)))[0])
g = sp.factor(sp.fraction(sp.together(I4n.subs(N, Nsol)))[0])
print("H  numerator factors:", [(str(a)[:80], b, sp.Poly(a, A, s).total_degree()) for a, b in sp.factor_list(h)[1]])
print("I4 numerator factors:", [(str(a)[:80], b, sp.Poly(a, A, s).total_degree()) for a, b in sp.factor_list(g)[1]])
excluded = [A, A - 1, A + 1, A**2 + 1, s, s - 1, 2*s - 3, 4*s - 5]


def core(e):
    out = []
    for a, b in sp.factor_list(e)[1]:
        if any(sp.expand(a - x) == 0 or sp.expand(a + x) == 0 for x in excluded):
            continue
        out.append(a)
    return out


hc, gc = core(h), core(g)
print("core factors: H", len(hc), "I4", len(gc))
sols = []
for a in hc:
    for b in gc:
        r = sp.resultant(a, b, s)
        rl = sp.factor_list(r)
        print("Res_s degree in A:", sp.Poly(r, A).degree(), "factor degrees:",
              [(sp.Poly(q, A).degree(), e) for q, e in rl[1]])
        for q, e in rl[1]:
            qp = sp.Poly(q, A)
            for root in qp.real_roots():
                a0 = sp.N(root, 60)
                if a0 <= 1:
                    continue
                # common real roots s of a(A0, s), b(A0, s)
                pa = sp.Poly(a.subs(A, root), s)
                for sr in sp.Poly(sp.N(a.subs(A, a0), 60), s).nroots(n=50, maxsteps=200):
                    if abs(sp.im(sr)) > 1e-30:
                        continue
                    sr = sp.re(sr)
                    val = abs(sp.N(b.subs({A: a0, s: sr}), 50))
                    scale = sum(abs(sp.N(c, 30)) for c in sp.Poly(sp.N(b.subs(A, a0), 60), s).coeffs())
                    if val < 1e-30 * scale:
                        Nv = sp.N(Nsol.subs({A: a0, s: sr}), 40)
                        sols.append((a0, sr, Nv, qp.degree()))
print("\nreal common zeros with A > 1 (A, s = om/nu, N = nu^2, degree of the factor in A):")
for a0, sr, Nv, d in sols:
    tag = "REAL nu" if Nv > 0 else "nu^2 < 0: not real"
    print(f"  A = {sp.N(a0, 25)}, s = {sp.N(sr, 25)}, nu^2 = {sp.N(Nv, 25)}  [{tag}; degree {d}]")
    if Nv > 0:
        nv = sp.sqrt(Nv)
        vals = {A: a0, nu: nv, om: sr * nv, J: (sr * nv - nv) * a0}
        print("     check H, pp, I4, I2:", [sp.N(e.subs(vals), 12) for e in (H, pp, I4)],
              sp.N((J + (nu - om) * A).subs(vals), 12))
print("count real with nu real:", sum(1 for x in sols if x[2] > 0))
print("done")
