"""X83 wall.md 'Exceptional amplitudes and profiles' (wall_exceptional.py) without the face H40, the only one of
the thirteen polarized faces containing h_FFFF. On a 9-row invariant S the other twelve faces vanish (H41..H44 are
the h_FFFF-free combinations, Lemma H''). Recomputes the reduced profile ideal at B = 4, L = 4X/3, P = 2X/3."""
import sys
from pathlib import Path
import sympy as s

sys.path.insert(0, "/home/d92/Code/mhd/swarm/X83")
X, B, L, P, u, v, du, dv = s.symbols("X B L P u v du dv")
prof = s.symbols("hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG")
src = Path("/home/d92/Code/mhd/swarm/X83/brief/vwall_faces.txt").read_text().splitlines()
faces = {key: s.sympify(expr) for key, expr in (line.split('|') for line in src)}
print("faces containing hFFFF:", [k for k, f in faces.items() if f.has(prof[7])])
dst = 1-X**2


def work(b, drop):
    rows = {key: s.expand(f.xreplace({B: s.Integer(b), P: L/2, v: u/2, dv: du/2})) for key, f in faces.items()}
    w = rows["L4_W11"]
    pivot = w.coeff(u)
    U = s.cancel(-w.subs(u, 0)/pivot)

    def D(f):
        return s.expand(dst*s.diff(f, X)+U*s.diff(f, L))
    rows = {key: s.expand(f.xreplace({u: U, du: D(U)})) for key, f in rows.items() if key not in drop}
    G = []
    for k, f in rows.items():
        G += s.Poly(f.subs({L: 4*X/3}), X).all_coeffs()
    gb = s.groebner(G, *prof, order='lex')
    print("B", b, "faces", list(rows), "\n  reduced profile ideal:", list(gb), flush=True)
    return gb


full = work(4, ())
nine = work(4, ("H40",))
exp_nine = s.groebner([g for g in full.exprs if not g.has(prof[7])], *prof, order='lex')
print("without H40 the ideal equals the full one with hFFFF freed:", list(nine) == list(exp_nine))
