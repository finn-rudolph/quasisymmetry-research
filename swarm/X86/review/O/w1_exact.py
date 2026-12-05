"""Fork O: exact first coefficient w1 of t^2 D^2 d on the ordinary W graph (lane field), against z1(h, r)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "X84"))
from affine_vanish import Free
import sympy as sp

ch = Free("review", 1)
r_ = ch.r
Vf = ch.field["V"]
loc = {k: sp.Symbol(k) for k in r_.names}
e = sp.sympify(str(Vf).replace("^", "**"), locals=loc)
n, z, A, T, U, V, L, c, d, ic, id_ = (sp.Symbol(k) for k in ("n", "z", "A", "T", "U", "V", "L", "c", "d", "ic", "id"))
r, h = sp.symbols("r h")
base = {U: (1 + r)/16, V: (1 + h)/16, L: 1, ic: 1/c, id_: 1/d}
zero = {n: 0, z: 0, A: 0, T: 0}
const = sp.simplify(e.subs(zero).subs(base))
Vn, Vz, VA = (sp.diff(e, v).subs(zero).subs(base) for v in (n, z, A))
hF, omG = sp.symbols("hF omG")
n1 = -(c*h**2*r + c*h**2 - 9*c*h*r + 9*c*h + 2*c*r - 4*c + d*h*r**2 - 9*d*h*r + 2*d*h + d*r**2 + 9*d*r - 4*d
       - 12*h*hF*omG*r + 4*h*hF*omG + 4*hF*omG*r + 4*hF*omG)/(2*(3*h*r - h - r - 1))
zl = lambda a, b: -(b*a**2 - 16*b*a + 7*b - 3*a**2 - 8*a + 19)/(32*(3*b*a - b - a - 1))
z1 = zl(r, h)
w1 = sp.factor(sp.simplify(Vn*n1 + Vz*z1 + VA))
print("static V-field value", const)
print("w1", w1)
print("w1 - z1(h,r)", sp.simplify(w1 - zl(h, r)))
print("complete")
