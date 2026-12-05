"""Varying-centre wall: the profile-free subsystem W, M, N (N = W31). Factor N after solving W, M for (dL, dP);
for each factor F, test whether F = 0 is invariant under the residue field V (V(F) in (F) after removing guards)."""
import time
from pathlib import Path
import sympy as sp
t0 = time.time()
X, L, u, du, P, v, dv, B = sp.symbols("X L u du P v dv B")
faces = {}
for line in Path("swarm/X83/brief/vwall_faces.txt").read_text().splitlines():
    k, e = line.split("|")
    faces[k] = sp.sympify(e)
W, M, N = faces["L4_W11"], faces["W30"], faces["W31"]
sol = sp.solve([W, M], [u, v], dict=True)[0]
fu, fv = sp.factor(sol[u]), sp.factor(sol[v])
print("dL =", fu)
print("dP =", fv)
dX, dB = 1 - X**2, B * (2 * P - L)


def V(f):
    return sp.together(sp.diff(f, X) * dX + sp.diff(f, B) * dB + sp.diff(f, L) * fu + sp.diff(f, P) * fv)


Ns = N.subs({du: V(fu), dv: V(fv)}, simultaneous=True).subs({u: fu, v: fv}, simultaneous=True)
num, den = sp.fraction(sp.together(Ns))
fl = sp.factor_list(sp.expand(num))
print("N numerator factors:", [(str(f) if sp.Poly(f, X, B, L, P).total_degree() <= 3 else f"<deg {sp.Poly(f, X, B, L, P).total_degree()}>", e) for f, e in fl[1]], "const", fl[0])
print("N denominator:", sp.factor(den))
for f, e in fl[1]:
    if not (f.has(L) or f.has(P)):
        continue
    Vf = sp.numer(sp.together(V(f)))
    q, r = sp.div(sp.expand(Vf), sp.expand(f), X, B, L, P)
    rem = sp.reduced(sp.expand(Vf), [sp.expand(f)], L, P, B, X)[1]
    print("factor of degree", sp.Poly(f, X, B, L, P).total_degree(), ": V(F) mod F == 0 ?", sp.expand(rem) == 0, flush=True)
    if sp.Poly(f, X, B, L, P).total_degree() <= 3:
        print("   F =", f)
print("time %.1f s" % (time.time() - t0))
print("EXIT 0")
